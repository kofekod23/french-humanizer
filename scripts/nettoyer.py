#!/usr/bin/env python3
"""Nettoyage typographique d'un texte français, avant le repérage et avant de livrer.

Ce que fait le script :
  1. supprime les caractères invisibles (largeur nulle, marques bidi, BOM,
     césure conditionnelle, caractères « tag ») sans casser les émojis composés ;
  2. ramène les espaces exotiques à l'espace simple, sans toucher aux espaces
     insécables déjà en place ;
  3. normalise en NFC, retire les espaces en fin de ligne, les espaces doubles
     et les lignes vides en trop ;
  4. pose les espaces insécables du français là où une espace simple précède
     déjà le signe (; : ! ? % et guillemets), sauf avec --sans-typo-fr ;
  5. en option, retire le balisage Markdown (--sans-markdown) et remplace les
     tirets d'incise par des virgules (--tirets) ;
  6. avec --rapport, liste ce qui a changé puis lance scan.py sur le résultat.

Les étapes 1 et 2 portent sur tout le texte. Les suivantes laissent intacts le
frontmatter, les blocs de code, les lignes indentées de quatre espaces, le code
en ligne, les adresses web et les cibles de liens.

Le script lit de la prose : texte brut ou Markdown. Il refuse un fichier de
code ou de données (.py, .json, .csv…), dont il prendrait le contenu pour des
phrases. Pour un commentaire de code, passer son texte sur l'entrée standard.

Le script ne change ni les mots ni les phrases : c'est le travail de la
réécriture.

Usage :
    python3 nettoyer.py entree.txt -o sortie.txt --rapport
    cat brouillon.md | python3 nettoyer.py --tirets --sans-markdown
"""
from __future__ import annotations

import argparse
import contextlib
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ZWJ = "\u200d"  # liant sans chasse, qui compose certains émojis
DRAPEAU_NOIR = "\U0001f3f4"  # ouvre les drapeaux écrits en caractères « tag » (Écosse, pays de Galles)
TAGS = ("\U000e0020", "\U000e007f")
INSECABLE = "\u00a0"
FINE_INSECABLE = "\u202f"
BLANCS = " \\t" + INSECABLE + FINE_INSECABLE  # pour une classe de caractères

# Toutes les espaces Unicode, sauf l'espace simple et les deux insécables du français
ESPACES_EXOTIQUES = {chr(c) for c in range(0x3001)
                     if unicodedata.category(chr(c)) == "Zs"} - {" ", INSECABLE, FINE_INSECABLE}
SEPARATEURS_DE_LIGNE = {"\u2028", "\u2029"}
EXTENSIONS_DE_PROSE = {"", ".md", ".markdown", ".mdx", ".txt", ".text"}

# Passages à ne pas toucher, remplacés par un jeton le temps du nettoyage
PROTEGE = re.compile(
    r"\A---\n.*?\n---[ \t]*$"                                         # frontmatter
    r"|^[ \t]*(?P<cloture>```|~~~).*?(?:^[ \t]*(?P=cloture)[ \t]*$|(?=\n*\Z))"  # bloc de code
    r"|^(?: {4,}|\t)[ \t]*(?![-*+] |\d+[.)] )\S[^\n]*$"               # ligne indentée (code), hors liste
    r"|(?<!`)(?P<accents>`+)(?!`)[^\n]+?(?<!`)(?P=accents)(?!`)"       # code en ligne
    r"|(?<=\])\([^()\s]*\)"                                           # cible de lien
    r"|https?://[^\s<>»*]+",                                          # adresse web
    flags=re.S | re.M)
PORTEE = 300  # longueur maximale d'un gras ou d'un italique : borne le temps de recherche

INCISE = re.compile(
    rf"(?<=\S)[{BLANCS}]*(?:[\u2014\u2015][{BLANCS}]*)+"  # cadratin ou barre horizontale
    rf"|(?<=\S)[{BLANCS}]+\u2013[{BLANCS}]+(?=\S)")      # demi-cadratin entre deux espaces

MARKDOWN = [
    (r"^ {0,3}#{1,6}[ \t]+", "", "titre"),
    (rf"\*\*(?=\S)(.{{1,{PORTEE}}}?)(?<=\S)\*\*", r"\1", "gras"),
    (rf"(?<!\w)__(?=\S)(.{{1,{PORTEE}}}?)(?<=\S)__(?!\w)", r"\1", "gras"),
    (rf"(?<![*\w])\*(?=[^\s*])(.{{1,{PORTEE}}}?)(?<=[^\s*])\*(?![*\w])", r"\1", "italique"),
    (rf"(?<!\w)_(?=[^\s_])(.{{1,{PORTEE}}}?)(?<=[^\s_])_(?!\w)", r"\1", "italique"),
    (r"^[ \t]*(?:[-*_][ \t]*){3,}$", "", "filet horizontal"),
]


def _nom(car: str) -> str:
    return f"{unicodedata.name(car, 'sans nom')} (U+{ord(car):04X})"


def _liant_d_emoji(texte: str, i: int) -> bool:
    """Vrai si le liant en position i tient un émoji composé (teint, variante, couple)."""
    if not 0 < i < len(texte) - 1:
        return False
    return (unicodedata.category(texte[i - 1]) in {"So", "Sk", "Mn"}
            and unicodedata.category(texte[i + 1]) == "So")


def supprimer_invisibles(texte: str, compteur: Counter) -> str:
    """Retire les caractères de format (catégorie Cf), sauf dans un émoji composé."""
    sortie = []
    dans_drapeau = False
    for i, car in enumerate(texte):
        if unicodedata.category(car) != "Cf":
            sortie.append(car)
            dans_drapeau = car == DRAPEAU_NOIR
            continue
        # shortcut: tout caractère tag collé à un drapeau noir est gardé,
        # à resserrer si des textes cachent un message derrière ce drapeau
        if dans_drapeau and TAGS[0] <= car <= TAGS[1]:
            sortie.append(car)
            continue
        dans_drapeau = False
        if car == ZWJ and _liant_d_emoji(texte, i):
            sortie.append(car)
            continue
        compteur[f"invisible : {_nom(car)}"] += 1
    return "".join(sortie)


def normaliser_espaces(texte: str, compteur: Counter) -> str:
    sortie = []
    for car in texte:
        if car in ESPACES_EXOTIQUES:
            compteur[f"espace : {_nom(car)}"] += 1
            sortie.append(" ")
        elif car in SEPARATEURS_DE_LIGNE:
            compteur[f"saut de ligne : {_nom(car)}"] += 1
            sortie.append("\n")
        else:
            sortie.append(car)
    return "".join(sortie)


def masquer(texte: str) -> tuple[str, list[str], str]:
    """Remplace chaque passage protégé par un jeton, pour que les règles ne le voient pas.

    La borne des jetons est un caractère à usage privé absent du texte : rien
    dans le texte ne peut donc passer pour un jeton.
    """
    borne = next(chr(c) for c in range(0xE000, 0xF900) if chr(c) not in texte)
    morceaux: list[str] = []

    def jeton(m: re.Match) -> str:
        morceaux.append(m.group(0))
        return f"{borne}{len(morceaux) - 1}{borne}"

    return PROTEGE.sub(jeton, texte), morceaux, borne


def demasquer(texte: str, morceaux: list[str], borne: str) -> str:
    return re.sub(f"{borne}(\\d+){borne}", lambda m: morceaux[int(m.group(1))], texte)


def liberer_code(morceau: str, regles, compteur: Counter) -> str:
    """Retire les accents graves d'un code en ligne, si les règles n'y changeraient rien.

    Un code comme `__init__` ou `a ? b` garde ses accents graves : sans eux, un
    second passage le prendrait pour de la prose et l'abîmerait.
    """
    n = len(morceau) - len(morceau.lstrip("`"))
    contenu = morceau[n:len(morceau) - n].strip()
    if not n or "\n" in morceau or not contenu or regles(contenu, Counter()) != contenu + "\n":
        return morceau
    compteur["markdown : code en ligne"] += 1
    return contenu


def retirer_markdown(texte: str, compteur: Counter) -> str:
    for motif, remplacement, nom in MARKDOWN:
        texte, n = re.subn(motif, remplacement, texte, flags=re.M)
        if n:
            compteur[f"markdown : {nom}"] += n
    return texte


def remplacer_tirets(texte: str, compteur: Counter) -> str:
    """Remplace les tirets d'incise par des virgules.

    Un tiret en tête de ligne (réplique de dialogue, élément de liste) reste en
    place, comme le demi-cadratin d'un intervalle (2015–2019).
    """
    def virgule(m: re.Match) -> str:
        avant = texte[m.start() - 1]
        apres = texte[m.end():m.end() + 1]
        if apres in (".", ",", ")"):
            return ""
        if avant in (",", ";", ":", "("):
            return " "
        return "," if apres in ("", "\n") else ", "

    texte, n = INCISE.subn(virgule, texte)
    if n:
        compteur["tiret d'incise remplacé par une virgule"] += n
    return texte


def mise_au_propre(texte: str, garder_retours: bool) -> str:
    """Espaces de fin de ligne, espaces doubles et lignes vides en trop."""
    lignes = texte.split("\n")
    sortie = []
    for i, ligne in enumerate(lignes):
        suivante = lignes[i + 1] if i + 1 < len(lignes) else ""
        # deux espaces en fin de ligne forcent un retour à la ligne en Markdown
        retour = garder_retours and ligne.endswith("  ") and ligne.strip() and suivante.strip()
        ligne = ligne.rstrip()
        if not ligne.lstrip().startswith("|"):  # un tableau garde son alignement
            ligne = re.sub(r"(?<=\S) {2,}(?=\S)", " ", ligne)
        sortie.append(ligne + "  " if retour else ligne)
    texte = re.sub(r"\n{3,}", "\n\n", "\n".join(sortie)).strip("\n")
    return texte + "\n" if texte else ""


def typo_francaise(texte: str, compteur: Counter) -> str:
    """Rend insécable l'espace simple qui précède déjà un signe double.

    On ne crée jamais d'espace : « Ah! » ou « 12:30 » restent tels quels.
    """
    regles = [
        (r"(?<=\S) (?=[;?]|!(?!\[))", FINE_INSECABLE),  # ![…] ouvre une image Markdown
        (r"(?<=\S) (?=:(?:\s|$))", INSECABLE),
        (r"(?<=\d) (?=%)", INSECABLE),
        (r"(?<=«) ", INSECABLE),
        (r" (?=»)", INSECABLE),
    ]
    total = 0
    for motif, remplacement in regles:
        texte, n = re.subn(motif, remplacement, texte, flags=re.M)
        total += n
    if total:
        compteur["espace insécable posée"] += total
    return texte


def nettoyer(texte: str, typo_fr: bool = True, sans_markdown: bool = False,
             tirets: bool = False) -> tuple[str, Counter]:
    compteur: Counter = Counter()
    texte = supprimer_invisibles(texte, compteur)
    texte = normaliser_espaces(texte, compteur)
    texte = unicodedata.normalize("NFC", texte).replace("\r\n", "\n").replace("\r", "\n")
    texte, morceaux, borne = masquer(texte)

    def regles(prose: str, compte: Counter) -> str:
        if sans_markdown:
            prose = retirer_markdown(prose, compte)
        if tirets:
            prose = remplacer_tirets(prose, compte)
        prose = mise_au_propre(prose, garder_retours=not sans_markdown)
        return typo_francaise(prose, compte) if typo_fr else prose

    texte = regles(texte, compteur)
    if sans_markdown:
        morceaux = [liberer_code(m, regles, compteur) for m in morceaux]
    return demasquer(texte, morceaux, borne), compteur


def ecrire_rapport(compteur: Counter, avant: int, apres: int) -> str:
    lignes = ["=== Nettoyage ===", f"Caractères : {avant} avant, {apres} après"]
    if compteur:
        lignes += [f"  {n:>5} x {nom}" for nom, n in compteur.most_common()]
    else:
        lignes.append("  Rien à nettoyer.")
    return "\n".join(lignes) + "\n\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Nettoyage typographique d'un texte français.")
    ap.add_argument("entree", nargs="?", default="-",
                    help="fichier à nettoyer (défaut : entrée standard)")
    ap.add_argument("-o", "--sortie", help="fichier de sortie, qui peut être le fichier d'entrée "
                                           "(défaut : sortie standard)")
    ap.add_argument("--sans-typo-fr", action="store_true",
                    help="ne pas poser les espaces insécables (registres relâchés)")
    ap.add_argument("--sans-markdown", action="store_true",
                    help="retirer titres, gras, italiques et filets")
    ap.add_argument("--tirets", action="store_true",
                    help="remplacer les tirets d'incise par des virgules")
    ap.add_argument("--rapport", action="store_true",
                    help="écrire sur la sortie d'erreur ce qui a changé et le repérage de scan.py")
    args = ap.parse_args()

    if args.entree != "-" and Path(args.entree).suffix.lower() not in EXTENSIONS_DE_PROSE:
        sys.stderr.write(f"nettoyer.py : {args.entree} n'est ni du texte ni du Markdown. "
                         "Pour un commentaire de code, passer son texte sur l'entrée standard.\n")
        return 2
    try:
        octets = sys.stdin.buffer.read() if args.entree == "-" else Path(args.entree).read_bytes()
        brut = octets.decode("utf-8")
    except (OSError, UnicodeDecodeError) as erreur:
        sys.stderr.write(f"nettoyer.py : lecture impossible ({erreur})\n")
        return 2

    propre, compteur = nettoyer(brut, typo_fr=not args.sans_typo_fr,
                                sans_markdown=args.sans_markdown, tirets=args.tirets)
    if args.sortie:
        Path(args.sortie).write_text(propre, encoding="utf-8")
    else:
        sys.stdout.buffer.write(propre.encode("utf-8"))
        sys.stdout.flush()

    if args.rapport:
        import scan  # même dossier ; chargé ici pour que nettoyer() s'importe seul
        sys.stderr.write(ecrire_rapport(compteur, len(brut), len(propre)))
        with contextlib.redirect_stdout(sys.stderr):
            scan.afficher(scan.analyser(args.sortie or "<texte nettoyé>", propre))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:  # sortie coupée par head ou less
        sys.exit(0)
