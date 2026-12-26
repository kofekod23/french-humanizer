#!/usr/bin/env python3
"""Tests du nettoyage typographique. Sans dépendance :

    python3 tests/test_nettoyer.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from nettoyer import nettoyer  # noqa: E402
from scan import analyser  # noqa: E402

INSEC, FINE = "\u00a0", "\u202f"


def propre(texte: str, **options) -> str:
    return nettoyer(texte, **options)[0]


def test_invisibles_retires_et_comptes():
    sortie, compteur = nettoyer("Bon\u200bjour\ufeff, le mon\u00adde\u2060.\n")
    assert sortie == "Bonjour, le monde.\n"
    assert sum(compteur.values()) == 4


def test_emojis_composes_intacts():
    for emoji in ("👨🏽\u200d💻", "🏳\ufe0f\u200d🌈", "👩\u200d❤\ufe0f\u200d👨",
                  "🏴\U000e0067\U000e0062\U000e0073\U000e0063\U000e0074\U000e007f"):
        assert propre(f"Bravo {emoji} à tous\n") == f"Bravo {emoji} à tous\n", emoji
    # hors émoji, le liant et les caractères tag restent des invisibles à retirer
    assert propre("mot\u200dmot et x\U000e0041y\n") == "motmot et xy\n"


def test_aucun_invisible_ne_passe():
    import unicodedata
    permis = {0x09, 0x0A, 0x0D, 0x20, 0xA0, 0x202F}
    suspects = {c for c in range(0x110000) if not 0xD800 <= c < 0xE000
                and unicodedata.category(chr(c)) in ("Cf", "Cc", "Zl", "Zp", "Zs")}
    for plage in ((0x034F, 0x0350), (0x115F, 0x1161), (0x17B4, 0x17B6), (0x180B, 0x1810), (0x2800, 0x2801),
                  (0x3164, 0x3165), (0xFE00, 0xFE10), (0xFFA0, 0xFFA1), (0xE0100, 0xE01F0)):
        suspects |= set(range(*plage))
    suspects -= permis
    sortie = propre("\n\n".join(f"mot{chr(c)}mot" for c in sorted(suspects)))
    assert not {ord(c) for c in sortie} & suspects


def test_message_cache_derriere_un_emoji():
    message = "".join(chr(0xE0100 + o) for o in b"cache") + chr(0xFE0F) * 3
    assert propre(f"Bravo \u2764{chr(0xFE0F)}{message} !\n", typo_fr=False) == f"Bravo \u2764{chr(0xFE0F)} !\n"
    assert propre(f"1{chr(0xFE0F)}{chr(0x20E3)} puis\n") == f"1{chr(0xFE0F)}{chr(0x20E3)} puis\n"


def test_citation_d_assistant():
    marque = f"{chr(0xE200)}cite{chr(0xE202)}turn0search1{chr(0xE201)}"
    assert propre(f"Le prix baisse.{marque}\n") == "Le prix baisse.\n"


def test_lettres_sosies_et_stylisees():
    o, a = chr(0x43E), chr(0x430)
    assert propre(f"Le m{o}t {a} compté\n") == "Le mot a compté\n"
    gras = "".join(chr(0x1D400 + ord(c) - ord("A")) for c in "MOT")
    assert propre(f"{gras} {chr(0xFF41)}\n") == "MOT a\n"
    # vrai cyrillique, unités et symboles grecs restent
    for texte in ("Le mot \u043c\u043e\u0441\u043a\u0432\u0430 est russe\n", "5 \u03bcm, \u0394T, \u03a9, \u00b5F, x\u00b2\n"):
        assert propre(texte) == texte


def test_espaces_exotiques_mais_insecables_gardees():
    assert propre("un\u2009deux\u3000trois\n") == "un deux trois\n"
    texte = f"1{INSEC}455{INSEC}746 habitants, 12{INSEC}V, M.{INSEC}Durand\n"
    assert propre(texte) == texte
    assert propre(texte, typo_fr=False) == texte


def test_typographie_francaise():
    assert propre("Quoi ? Oui ! Voici : « un mot » ; 24 % de plus\n") == (
        f"Quoi{FINE}? Oui{FINE}! Voici{INSEC}: «{INSEC}un mot{INSEC}»{FINE}; 24{INSEC}% de plus\n")
    # on ne crée jamais d'espace, et une image Markdown n'est pas une exclamation
    assert propre("Ah! voir ![logo](a.png) à 12:30\n") == "Ah! voir ![logo](a.png) à 12:30\n"
    assert propre("Quoi ? Oui !\n", typo_fr=False) == "Quoi ? Oui !\n"


def test_code_liens_et_frontmatter_proteges():
    texte = ("---\ntitre: a  b ? c\n---\n\n"
             "Le test `a ? b : c  ;` et `__init__` restent.\n\n"
             "```python\nx = a ? b : c\n\n\n\ny = __init__  # deux  espaces\n```\n\n"
             "Voir [la doc](https://exemple.fr/a_b_?x=1 ) et https://exemple.fr/?q=a__b__c !\n")
    sortie = propre(texte, sans_markdown=True, tirets=True)
    assert "titre: a  b ? c" in sortie
    # un code que les règles abîmeraient garde ses accents graves
    assert "`a ? b : c  ;`" in sortie and "`__init__` restent" in sortie
    assert "x = a ? b : c\n\n\n\ny = __init__  # deux  espaces" in sortie
    assert "https://exemple.fr/?q=a__b__c" in sortie
    assert sortie.startswith("---\n")
    assert propre("Des `` a `b`  c `` ici\n") == "Des `` a `b`  c `` ici\n"
    assert propre("Voir **https://exemple.fr** !\n", sans_markdown=True) == f"Voir https://exemple.fr{FINE}!\n"


def test_lignes_indentees():
    code = "Exemple :\n\n    if a != b:\n        d = {'k' : 1}  # deux  espaces ?\n"
    assert propre(code, sans_markdown=True, tirets=True) == code.replace("Exemple :", f"Exemple{INSEC}:")
    # une liste imbriquée reste de la prose
    assert propre("- un\n    - deux ?\n") == f"- un\n    - deux{FINE}?\n"


def test_fichier_de_code_refuse():
    import subprocess
    import tempfile
    script = Path(__file__).resolve().parent.parent / "scripts" / "nettoyer.py"
    with tempfile.TemporaryDirectory() as dossier:
        source = Path(dossier) / "module.py"
        source.write_text("if a != b :\n    pass\n", encoding="utf-8")
        fini = subprocess.run([sys.executable, str(script), str(source), "-o", str(source)],
                              capture_output=True, text=True)
        assert fini.returncode == 2 and "ni du texte ni du Markdown" in fini.stderr
        assert source.read_text(encoding="utf-8") == "if a != b :\n    pass\n"
        texte = Path(dossier) / "note.txt"
        texte.write_text("Quoi ?\n", encoding="utf-8")
        assert subprocess.run([sys.executable, str(script), str(texte), "-o", str(texte)]).returncode == 0
        assert texte.read_text(encoding="utf-8") == f"Quoi{FINE}?\n"


def test_faux_jeton_dans_le_texte():
    a, b = chr(0xE000), chr(0xE001)
    texte = f"x {a}0{a} y {b}0{b} `c`\n"
    assert propre(texte) == texte


def test_sources_sans_caractere_invisible():
    # un caractère invisible écrit tel quel dans le code se perd au premier copier-coller
    import unicodedata
    for source in Path(__file__).resolve().parent.parent.glob("*/*.py"):
        for car in source.read_text(encoding="utf-8"):
            categorie = unicodedata.category(car)
            assert categorie not in ("Cf", "Co", "Zl", "Zp") and (categorie != "Zs" or car == " "), (
                source.name, f"U+{ord(car):04X}")


def test_tirets_incise_et_dialogue():
    texte = ("— Bonjour, dit-elle.\n— Bonsoir.\n\n"
             "Le projet — lancé en 2015–2019 — avance – lentement —.\n"
             "Une fin de ligne —\nla suite.\n")
    assert propre(texte, tirets=True) == (
        "— Bonjour, dit-elle.\n— Bonsoir.\n\n"
        "Le projet, lancé en 2015–2019, avance, lentement.\n"
        "Une fin de ligne,\nla suite.\n")
    assert propre("Un mot — un autre\n") == "Un mot — un autre\n"  # sans l'option, rien ne bouge
    assert propre("a \u2014 \u2014 b\n", tirets=True) == "a, b\n"


def test_sans_markdown():
    texte = ("# Titre\n\nUn **gras**, un *italique*, un _autre_ et snake_case_ici.\n\n"
             "* puce une\n* puce *deux*\n\n---\n\nFin `code` ici.\n")
    assert propre(texte, sans_markdown=True) == (
        "Titre\n\nUn gras, un italique, un autre et snake_case_ici.\n\n"
        "* puce une\n* puce deux\n\nFin code ici.\n")
    assert propre("Du `code` # pas un titre\n", sans_markdown=True) == "Du code # pas un titre\n"


def test_mise_au_propre():
    assert propre("\n\nUn  mot   ici.   \r\n\r\n\r\n\r\nFin.") == "Un mot ici.\n\nFin.\n"
    assert propre("  indenté  deux\n| a   | b  |\n") == "  indenté deux\n| a   | b  |\n"
    assert propre("vers un  \nretour forcé\n") == "vers un  \nretour forcé\n"
    assert propre("vers un  \nretour forcé\n", sans_markdown=True) == "vers un\nretour forcé\n"
    assert propre("") == ""


def test_idempotence():
    texte = ("# Titre\n\nQuoi ? « Oui » : 24 % — vraiment — de **mieux** !  \n"
             "— Dialogue\n\n```\na ? b\n```\nFin\u200b.\n")
    cas = [texte, "`*x*` et *y* puis `# titre` et `scan.py`\n", "a\n```\nb", "a \u2014 \u2014 b\n"]
    for options in ({}, {"tirets": True}, {"sans_markdown": True, "tirets": True}, {"typo_fr": False}):
        for brut in cas:
            une_fois = propre(brut, **options)
            assert propre(une_fois, **options) == une_fois, (brut, options)


def test_longue_ligne_sans_lenteur():
    import time
    debut = time.perf_counter()
    for brut in ("*a " * 20000, "**a " * 20000, "__a " * 20000, "_a " * 20000, "`a " * 20001):
        propre(brut, sans_markdown=True, tirets=True)
    assert time.perf_counter() - debut < 5


def test_scan_voit_a_travers_les_invisibles():
    cache = analyser("t", "Un enjeu\u00a0majeur, un rôle in\u200bcontournable.\n")
    assert len([c for c in cache.constats if c.motif == 14]) == 2
    tics = analyser("t", "Que vous soyez débutant ou expert, ce guide joue un rôle clé.\n")
    assert {c.motif for c in tics.constats} >= {15, 32}


def test_scan_repere_les_tics_linkedin():
    genere = "🚀 Un client m'a dit non.\n\nEt là, tout a changé.\n\nVoici ce que j'en retiens :\n\n" \
             "✅ L'écoute\n1️⃣ La clarté\n\nEt vous, qu'en pensez-vous ? 👇\n"
    libelles = [c.libelle for c in analyser("t", genere).constats]
    assert libelles.count("Émojis en puces") == 1
    assert "Une phrase par paragraphe" in libelles
    humain = "Le devis est signé, merci à toute l'équipe 👀\n\nOn attaque lundi.\n"
    assert [c.libelle for c in analyser("t", humain).constats] == ["Émoji"]


if __name__ == "__main__":
    tests = [f for nom, f in sorted(globals().items()) if nom.startswith("test_")]
    for test in tests:
        test()
    print(f"{len(tests)} tests passés")
