---
name: french-humanizer
description: Écrit ou réécrit une prose française pour qu'on la croie écrite par une personne et non générée par une IA, selon 42 registres (courrier, mail, juridique, presse, critique, fiche produit, README, commentaire de code, CV, lettre de motivation, post LinkedIn, billet, veille SEO, roadmap…) et 13 cadres (langage clair, note, communiqué, post-mortem…). Deux usages : rédiger un texte neuf en français (mail, article, post, note, billet, documentation) qui sonne humain dès le premier jet, ou réécrire un texte qui sent l'IA sans changer ce qu'il dit. À utiliser quand l'utilisateur demande de rédiger un texte en français, ou dit « humanise », « rends ce texte moins IA », « ça sent ChatGPT », « réécris plus naturel », « efface les traces d'IA », « retire les caractères invisibles », « passer les détecteurs d'IA », « humanizer en français », ou tape /french-humanizer. Aussi pour enrichir la skill : /french-humanizer add suivi du contexte (ou « ajoute ce texte au corpus ») puis d'un texte collé.
---

# French humanizer (humaniseur de texte IA en français)

Cette skill fait écrire une prose française qui se lit comme un texte humain : soit un texte neuf, rédigé ainsi dès le premier jet, soit un texte produit par un modèle de langue, réécrit sans changer ce qu'il affirme. Elle reprend la méthode de blader/humanizer (MIT) et l'adapte au français, avec un catalogue de motifs propre au français et des profils de registre tirés de textes humains publiés avant 2020 (jusqu'en 2021 pour quelques genres), avant que les assistants de rédaction se répandent.

Le but est un texte qu'un lecteur croit écrit par une personne et qu'un détecteur d'IA classe comme humain. Les deux se gagnent de la même façon, par la matière et le rythme (section « Face aux détecteurs »), jamais par des fautes volontaires.

## Pourquoi ces motifs existent

Un modèle choisit la suite la plus probable, donc la formulation qui convient au plus grand nombre de lecteurs et de sujets. Une personne écrit pour un lecteur et un sujet précis. Chaque motif du catalogue est une trace de ce choix par défaut : une phrase qui signale l'importance au lieu d'apporter un fait, un rythme appliqué par règle, une banalité habillée en tournant décisif, un reste de conversation, une explication de ce que le lecteur sait déjà.

## Rédiger un texte neuf

Quand l'utilisateur demande un texte en français (mail, article, post, note, billet, documentation) sans en fournir de version à réécrire, appliquer la même méthode avant d'écrire plutôt qu'après :

1. Corpus personnel, qui parle et à qui, registre : étapes 1 à 3 du déroulé ci-dessous. Lire la section du profil et, s'il y en a, deux ou trois exemples du corpus pour ce contexte.
2. Réunir la matière : faits, chiffres, dates, exemples vécus que l'utilisateur a donnés. S'il en manque pour que le texte sonne juste, les demander plutôt que de les inventer.
3. Écrire le premier jet en visant les traits observés du profil, puis le relire avec le catalogue de motifs (étapes 4 à 7) et livrer la version corrigée.

Montrer seulement le texte final, sauf si l'utilisateur demande à voir la critique.

## Déroulé

1. **Consulter le corpus personnel.** Si l'utilisateur a ajouté des textes (voir la commande `add` plus bas), lancer `python3 scripts/ajouter.py profil`, puis `python3 scripts/ajouter.py exemples <contexte>` pour le contexte du texte à réécrire. Les textes de l'auteur priment sur le profil de registre pour la voix.
2. **Repérer qui parle.** Si l'utilisateur se présente (« je suis DAF », « je suis électricien », « je suis étudiante en alternance », « je suis CTO d'une startup », « j'écris à mon propriétaire »), appliquer la section « Qui parle, à qui » ci-dessous avant de choisir le registre.
3. **Identifier le registre.** Lire le texte et choisir l'un des 42 profils de `references/registres.md` (le sommaire est en tête du fichier). Pour la presse, situer d'abord le texte sur l'échelle du plus léger au plus soutenu : une IA écrit tout au même niveau moyen, un journaliste s'ancre nettement à un bout. Si l'utilisateur demande une forme précise ou un personnage, lire aussi la section « Cadres et voix ». Si aucun profil ne colle, appliquer les règles générales. Si le registre est ambigu et que l'enjeu le justifie (lettre officielle, acte), demander. Lire la section du profil choisi avant de réécrire.
4. **Repérer les motifs.** Parcourir `references/motifs-ia-fr.md`, du plus fort au plus faible. Les cinq premiers justifient une correction dès la première occurrence. Ceux marqués *faible isolé* ne comptent que s'ils s'accumulent dans un même passage. Pour un long texte ou un dossier, `python3 scripts/scan.py fichier.md` donne un premier repérage chiffré (lexique, tirets, titres en capitales, connecteurs en série, uniformité des phrases).
5. **Premier jet.** Réécrire sans tenir la structure d'origine pour acquise : fusionner, couper, réordonner si le fond y gagne. Viser les traits observés du profil (longueur des phrases, vocabulaire, ponctuation, formules d'usage).
6. **Contrôle.** Relire le premier jet en se demandant ce qui fait encore « écrit par une IA » et le noter en deux ou trois lignes. Vérifier la fidélité : chaque nom, chiffre, date, citation, référence vient de la source ou de l'auteur.
7. **Version finale.** Corriger ce que le contrôle a relevé, puis passer le texte par `scripts/nettoyer.py` (section « Nettoyage typographique ») et le livrer tel qu'il en sort.

Quand l'utilisateur colle un texte, montrer : la liste courte des motifs trouvés (les plus forts d'abord), le premier jet, la critique, la version finale. Quand il donne un fichier de texte ou de Markdown, le passer d'abord par `scripts/nettoyer.py`, puis ne modifier que la prose : code, données, frontmatter, cibles de liens et citations restent intacts.

## Règles fixes

- **Ne rien inventer.** Si une phrase réclame un détail absent (chiffre, date, exemple vécu), demander plutôt que l'inventer. En juridique, ne jamais ajouter d'article, d'arrêt ou de date qui ne figure pas dans la source.
- **Accents et orthographe corrects**, majuscules accentuées comprises (À, É, Ç).
- **Pas de tiret cadratin (U+2014) ni de demi-cadratin (U+2013) en guise de ponctuation.** Remplacer par une virgule, un point, deux-points ou des parenthèses. Exception : l'échantillon de voix de l'auteur les utilise.
- **Ponctuation et typographie françaises** : voir la section suivante.
- **Garder les anglicismes d'usage.** Les mots anglais couramment employés dans le métier ou la vie courante (backlog, sprint, crawl, SEO, pitch, week-end, noms d'outils, commandes) sont normaux en français : on les laisse. Le motif 21 ne vise que les calques maladroits (« faire du sens », « adresser un problème », « délivrer de la valeur »).
- **Garder le niveau de langue du registre.** Ne pas rendre familier un courrier formel ni guinder un message entre amis. Tutoiement ou vouvoiement : conserver celui de la source.
- **Ne pas aplatir les opinions.** Un texte personnel garde ses avis, ses partis pris et ses tics voulus. Un texte technique ou de référence reste neutre et sobre.

## Qui parle, à qui

Quand l'utilisateur dit qui il est (« je suis… », « en tant que… », « je travaille comme… ») ou à qui il écrit, la prose doit sonner comme un vrai membre de ce métier ou de cette situation.

1. **Relever trois choses** : le métier ou le rôle (DAF, électricien, DRH, développeur, étudiant, locataire), le niveau (junior, senior, dirigeant), et le destinataire (client, recruteur, pair, administration, ami).
2. **Choisir le profil de registre** le plus proche (par exemple : électricien qui écrit à un client, courrier formel ou fiche technique ; DAF qui publie un article sur LinkedIn, profil 32 ; post LinkedIn court, profil 41 ; CTO qui écrit un billet, profil 33 ; DSI qui raconte sa semaine, profil 38 ; chef de projet qui tire les leçons d'un projet, profil 39 ; responsable produit qui explique sa roadmap, profil 40 ; candidat junior, profils 4, 29 et 30).
3. **Prendre le vocabulaire réel du métier** au niveau de l'auteur : un électricien parle de section, de calibre et de différentiel 30 mA sans les expliquer à un confrère, mais les explique à un particulier ; un DAF parle de clôture, de BFR et de trésorerie ; un développeur de déploiement, de dette, de dépendances. Un senior cite des chiffres de périmètre (équipe, budget) ; un junior parle de ses tâches et de ce qu'il a appris.
4. **Ajuster au destinataire** : on n'écrit pas à un pair comme à un client, ni à un recruteur comme à un ami. Tutoiement ou vouvoiement selon l'usage du milieu (souvent tutoiement entre développeurs, vouvoiement avec un client ou une administration).
5. **Ne jamais inventer d'expertise.** Le rôle déclaré règle le ton et le vocabulaire, pas les faits : on n'ajoute ni chiffre, ni référence normative, ni réalisation que l'utilisateur n'a pas donnés. S'il en faut pour que le texte sonne juste, les demander.
6. **Si le rôle ne correspond à aucun profil**, partir du profil le plus proche et demander une ou deux phrases écrites par l'utilisateur, ou proposer d'en ajouter avec `scripts/ajouter.py`.

Exemple : « Je suis artisan électricien, réécris ce mail à un client qui conteste mon devis. » Profil négociation (27) plus courrier formel (5) : phrases courtes, postes du devis nommés (fourniture, pose, mise en conformité), raison technique d'un écart en une phrase compréhensible par un particulier, proposition concrète (une option moins chère, un délai), vouvoiement, pas de jargon non expliqué.

## Cadres et voix

`references/cadres.md` contient 13 cadres, qui imposent une forme, et 7 voix de personnages. N'en lire que les règles communes et la section utile.

| Demande | Cadre |
|---|---|
| « en langage clair », courrier lu par tous | 1 |
| démarche ou page d'aide pour le public | 2 |
| « conclusion d'abord », BLUF, note à la direction, point d'avancement | 3 |
| réorganisation, nouvelle règle, mauvaise nouvelle aux équipes | 4 |
| « à la Orwell », « dégraisse » | 5 |
| « simple et percutant », Scott Adams | 6 |
| brève à parcourir sur Slack ou par mail, « façon Axios » | 7 |
| communiqué de presse | 8 |
| post-mortem, rapport d'incident | 9 |
| PR/FAQ, « working backwards » | 10 |
| mode opératoire, notice de maintenance, français rationalisé | 11 |
| guide d'API, tutoriel, notes de version | 12 |
| bouton, message d'erreur, aide en ligne | 13 |
| Ted Lasso, Jack Sparrow, Shrek, Yoda, Winnie l'ourson, Paddington, Bob Ross | voix |

- **Quand l'employer.** L'utilisateur nomme le cadre, ou demande le genre de texte qu'il sert (un post-mortem, un communiqué). Dans le doute, le profil de registre suffit. Une voix ne s'emploie que sur demande.
- **Priorité.** Règles fixes, puis forme exigée par le cadre, puis catalogue de motifs et profil. On ne retire pas une étiquette en gras que le cadre demande.
- **Contrôle.** Vérifier la liste « Contrôle » du cadre après l'étape 6.

## Ponctuation et typographie

Dans les registres soignés (juridique, courrier formel, presse, encyclopédique, lettre de motivation) :

- **Jamais de tiret cadratin ni demi-cadratin** comme ponctuation, ni de trait d'union isolé entre deux espaces qui en tiendrait lieu. Le tiret reste admis en tête de ligne pour une réplique de dialogue ou un élément de liste.
- **Guillemets français** « » avec une espace insécable à l'intérieur ; guillemets anglais "…" seulement pour une citation à l'intérieur d'une citation.
- **Espace insécable avant** ; : ! ? et avant le signe % ; aucune espace avant le point et la virgule.
- **Points de suspension** : trois points, jamais plus, et pas de point final après eux.
- **Nombres** : espace entre les milliers (1 455 746), virgule décimale (4,40 m), espace entre le nombre et l'unité (12 V, 24 %). Ordinaux abrégés 1er, 2e, 16e (pas 2ème ni 16ème). Siècles en petites capitales ou en chiffres romains (XXe siècle).
- **Majuscules** : accentuées (À, É, Ç). Titres et intertitres en minuscules sauf la première lettre et les noms propres.
- **Deux-points** : pour annoncer une explication ou une liste, pas pour créer un effet (motif 10).
- **Point-virgule** : bienvenu pour relier deux propositions liées ou séparer les éléments d'une énumération longue, comme le font les humains en juridique et en critique.

Dans les registres relâchés (forum, message entre amis, buzz), garder la ponctuation de l'auteur, même irrégulière ; ne rien « corriger » qui fasse partie de la voix, et ne pas ajouter de fautes.

## Nettoyage typographique

Un texte sorti d'un assistant ou d'un copier-coller garde des traces que la réécriture ne voit pas : caractères invisibles (espace de largeur nulle, marque d'ordre d'octets, césure conditionnelle, marques de sens d'écriture, sélecteurs de variante qui peuvent coder un message), lettres d'un autre alphabet glissées dans un mot, marqueurs de citation, espaces exotiques, balisage Markdown dans un mail, tirets d'incise, espace simple là où le français attend une insécable. `scripts/nettoyer.py` les retire sans changer un mot :

```
python3 scripts/nettoyer.py texte.md -o texte.md --tirets --rapport
python3 scripts/nettoyer.py --tirets --sans-markdown <<'FIN_DU_TEXTE'
[texte]
FIN_DU_TEXTE
```

- **Quand le lancer.** Sur la version finale, avant de la livrer, que le texte soit réécrit ou neuf. Sur un fichier de texte ou de Markdown reçu, avant le repérage. Livrer le texte tel qu'il sort du script, sans le retaper.
- **Jamais sur un fichier de code ou de données** (`.py`, `.js`, `.json`, `.csv`…) : le script le refuse, car il en prendrait le contenu pour des phrases. Pour un commentaire de code, passer seulement le texte du commentaire sur l'entrée standard, puis le remettre en place.
- **`--tirets`** remplace les tirets d'incise par des virgules. C'est un filet : pendant la réécriture, on choisit soi-même entre la virgule, le point, les deux-points et les parenthèses. Ne pas mettre l'option si l'échantillon de voix de l'auteur emploie des tirets, ni si le texte cite quelqu'un qui en met : le script ne distingue pas une citation du reste.
- **`--sans-markdown`** retire titres, gras, italiques et filets. À mettre quand le texte part là où le Markdown ne s'affiche pas (mail, courrier, LinkedIn, formulaire), jamais sur un README ou une documentation.
- **`--sans-typo-fr`** ne pose pas les insécables. À mettre dans les registres relâchés (forum, message entre amis), où l'on garde la ponctuation de l'auteur.
- **`--rapport`** écrit sur la sortie d'erreur ce qui a été retiré, puis le repérage de `scan.py` sur le résultat.

Le script laisse intacts les blocs de code, les lignes indentées de quatre espaces, le code en ligne, le frontmatter, les adresses web et les cibles de liens, les tirets de dialogue ou de liste, les insécables déjà posées et les émojis composés. Il ne crée jamais d'espace : il rend insécable celle qui précède déjà ; : ! ? % ou qui borde un guillemet.

Un filigrane statistique, inscrit dans le choix des mots par certains modèles, ne se voit pas et le script n'y peut rien. Une réécriture en profondeur l'affaiblit, mais rien ici ne permet de le mesurer : ne jamais promettre qu'il a disparu.

Sans terminal, appliquer les mêmes règles à la main : n'écrire ni caractère invisible ni tiret d'incise, et poser les insécables.

## Vérifier le résultat

- `python3 scripts/nettoyer.py texte.md --rapport > /dev/null` sur la version finale, avec les mêmes options que pour le nettoyage : le rapport doit dire « Rien à nettoyer ».
- `python3 scripts/scan.py texte.md`, pour un texte long ou réécrit ; inutile sur un texte court ou un README. Ce repérage est local, rien n'est envoyé en ligne. Le score doit avoir nettement baissé. Il mesure les motifs du catalogue, pas l'auteur. Exception : un texte court à étiquettes en gras (cadres 7 et 9) peut monter à 100 par sa seule forme. Dans ce cas, regarder les constats et non le score : il ne doit rester que le motif 24.
- Relire à voix haute : une phrase qu'on ne dirait jamais à ce lecteur-là est à revoir.

## Face aux détecteurs

**Aucun test en ligne par défaut.** La skill sert d'abord à bien rédiger. README, documentation, mail, note, article : écrire, relire, nettoyer, livrer, sans ouvrir de détecteur, sans le proposer et sans signaler que le texte n'a pas été testé. Un test se fait seulement si l'utilisateur le demande pour ce texte, ou si une consigne de son projet l'exige pour ce type de contenu ; une demande faite pour un texte ne vaut pas pour les suivants.

Les détecteurs (GPTZero, ZeroGPT, Compilatio, Lucide.ai pour le français, Pangram…) cherchent surtout une prose prévisible et régulière. Pour qu'ils classent le texte comme humain :

- **Réécrire en profondeur.** Changer l'ordre des idées, le découpage des phrases et l'angle d'attaque. Remplacer des mots par des synonymes laisse la structure du modèle en place.
- **Mettre de la matière que le modèle n'aurait pas trouvée** : un nom, une date, un montant, un détail vécu, donnés par l'auteur. S'ils manquent, les demander.
- **Casser la régularité** : une phrase de quatre mots à côté d'une de trente, des paragraphes inégaux, une idée laissée sans conclusion quand elle n'en appelle pas.
- **Choisir le mot de l'auteur** plutôt que le plus attendu : son jargon, ses tournures orales, ses avis tranchés.

### Le style « posé et lié » pour les articles techniques

Un texte sans aucun motif du catalogue (0/100 à `scan.py`) peut rester classé IA : ses tics ont disparu, pas sa construction. Mesuré le 30 décembre 2026 avec Pangram 4.2 sur un article réglementaire d'environ 2 400 mots, mêmes faits à chaque version :

| Style essayé | Résultat |
|---|---|
| Journalistique vif : accroches, phrases courtes, conseils à l'impératif | 63 % IA et 13 % humain sur le corps |
| Le même, réécrit avec plus de rythme et d'images | 100 % IA (extrait) |
| Oral, longues phrases à virgules | classé IA (extrait) |
| Liste de points, style fiche | 100 % IA (extrait) |
| Notice administrative | 3 extraits sur 8 classés humains, 2 mixtes, 3 IA ; raide à lire |
| **Posé et lié** | **96 % humain sur le corps, testé d'un bloc** |

C'est un seul article et un seul outil : un point de départ à essayer, pas une garantie. Il convient aux articles techniques, réglementaires ou professionnels, pas aux posts, mails ni textes d'opinion.

**À faire**

- Partir du sujet et le définir avant de le commenter : « Le contrôle périodique concerne les installations de plus de dix ans… ».
- Relier les idées dans la phrase par « qui », « puisque », « car », « lorsque », « alors que », « ce qui représente », « à moins que », « sans pouvoir dépasser ».
- Reprendre un nom par « celui-ci », « cette dernière », « il s'agit de », et admettre une répétition plutôt qu'un synonyme élégant.
- Donner la raison d'une consigne au lieu de la lancer : « La déclaration est à déposer avant le début des travaux, puisque c'est cette date qui ouvre le délai d'instruction ».
- Placer les précisions entre parenthèses ou en incise, là où elles tombent, même si la phrase s'allonge.
- Garder telles quelles les phrases écrites ou corrigées par une personne.

**À éviter**

- L'accroche ou la formule courte qui ferme un paragraphe : « Même règle pour les locataires. », « Ce n'est pas le cas partout. »
- Les deux-points à effet et l'étiquette en tête de phrase : « Autre contrainte : … »
- Les consignes à l'impératif en série : « Ouvrez… Cherchez… Relisez… »
- Les images qui dramatisent une règle : « un piège », « un verrou », « fixer la barre », « deux portes restent ouvertes ».
- La question posée puis résolue aussitôt.
- La raideur : « est à mesurer », « relèvent de », « ne pouvant être reprise » à chaque phrase. Si le texte se lit comme un arrêté, remettre un sujet et un verbe conjugué.

**Exemple** (écrit pour illustrer la méthode, non soumis à un détecteur)

Style vif :

> La déclaration ? Avant le début des travaux, jamais après. Un oubli coûte cher : tout le dossier repart de zéro. Même règle pour les locataires.

Style posé et lié :

> La déclaration est à déposer avant le début des travaux, puisque c'est cette date qui ouvre le délai d'instruction. Lorsqu'elle arrive après, le dossier doit être repris depuis le début, y compris si la demande vient d'un locataire.

**Accroche.** Un chapô journalistique peut rester classé IA alors que le reste passe. Le garder s'il sert le lecteur : quelques pourcents ne valent pas une ouverture plate.

### Tester en ligne, seulement sur demande

- **Vérifier d'abord le détecteur.** Lui soumettre un texte écrit par un modèle et non retouché : s'il le classe humain, l'écarter. Lui soumettre aussi un texte humain sur le même sujet, publié avant 2020 : s'il le classe IA, se méfier de son verdict pour ce genre de texte. Un score flatteur ne suffit pas non plus : le même article a obtenu 9 % IA chez ZeroGPT et 63 % chez Pangram. `scan.py` ne remplace pas un détecteur, il ne mesure que les motifs du catalogue.
- **Tester le texte entier**, dans sa version finale, et donner le résultat avec le nom de l'outil et la date. Des extraits servent à tâtonner, mais leur verdict varie : c'est le test d'un bloc qui compte. Dire ce qui n'a pas été testé (tableaux, FAQ, résumé) et ce qui a été retouché après le test.
- **Tâtonner avec méthode.** Écrire la même section dans trois ou quatre styles nettement différents, tester, puis étendre le style retenu, au lieu de retoucher quelques mots et de relancer.
- **Contrôler les faits après chaque version.** Comparer par script les nombres, dates et références de l'ancienne version et de la nouvelle : rien ne doit manquer ni s'ajouter.
- **Ne pas présenter le score comme une preuve.** « Classé humain » ne veut pas dire écrit par une personne. Si un client ou un éditeur demande si une IA a servi, le dire.
- **Réécrire les passages signalés depuis l'idée**, sans repartir de la phrase. Si tout le texte est refusé, rouvrir la matière d'origine et changer d'angle, de plan et d'exemple plutôt que retoucher.

Un cadre strict (langage clair, procédure, brève) rend la prose régulière, donc plus facile à classer comme générée. Si l'utilisateur veut à la fois un cadre et passer les détecteurs, le lui dire et lui laisser choisir.

Interdits : fautes volontaires, caractères sosies ou invisibles, tournures bancales, sens sacrifié pour un score. Ne jamais promettre le résultat : les détecteurs se trompent dans les deux sens, changent souvent, et un bon score chez l'un ne vaut pas pour les autres. La clarté passe avant le score : un texte classé humain mais pénible à lire est raté.

## Calibrer sur la voix de l'auteur

Si l'utilisateur fournit deux ou trois paragraphes de sa propre écriture, s'aligner dessus : longueur et rythme des phrases, mots favoris, ponctuation, tics délibérés (y compris des tirets s'il en met). L'échantillon prime sur le profil de registre quand ils divergent, sauf pour l'exactitude des faits et des références.

Exemple d'appel :

```
/french-humanizer

Voici un échantillon de mon écriture :
[2 ou 3 paragraphes]

Humanise ce texte (courrier formel) :
[texte]
```

## Commande `/french-humanizer add <contexte>`

L'utilisateur enrichit la skill depuis Claude Code ou l'app desktop en tapant, par exemple :

```
/french-humanizer add commercial
[texte collé]
```

`add` et `ajouter` sont synonymes. Le mot qui suit est le contexte (commercial, mail pro, juridique, LinkedIn, lettre de motivation…) ; il peut faire plusieurs mots. Dans ce cas, ne pas réécrire le texte collé : l'enregistrer tel quel.

1. **Récupérer le texte.** S'il n'est pas collé avec la commande, le demander, puis attendre.
2. **Savoir qui l'a écrit**, car un texte reçu ne doit jamais servir de modèle pour la voix de l'utilisateur. Si ce n'est pas dit (« mon mail », « un mail de client », « reçu »…), poser une seule question : l'a-t-il écrit lui-même, ou l'a-t-il reçu ? Un mail écrit par lui donne `mail-envoyé`, un autre texte écrit par lui `texte-modèle`, un mail reçu `mail-reçu`, tout autre texte d'un tiers `texte-autre`.
3. **Retirer les données sensibles** si l'utilisateur le demande, ou les signaler (numéros de compte, téléphones, adresses de particuliers) avant d'enregistrer. Ne rien changer d'autre au texte.
4. **Enregistrer** en passant le texte sur l'entrée standard, sans fichier intermédiaire dans le dépôt :

   ```
   python3 scripts/ajouter.py <type> - --registre "<contexte>" <<'FIN_DU_TEXTE'
   [texte]
   FIN_DU_TEXTE
   ```

   Lancer la commande depuis le dossier de la skill (`~/.claude/skills/french-humanizer` en général).
5. **Rendre compte en deux lignes** : ce qui a été enregistré, sous quel contexte, et l'éventuelle alerte du script (texte « de l'auteur » qui ressemble à de la prose IA). Si le script signale cette alerte, proposer de le retirer.

Autres commandes utiles : `/french-humanizer contextes` lance `python3 scripts/ajouter.py contextes` et montre ce qui est déjà enregistré ; `/french-humanizer exemples commercial` lance `python3 scripts/ajouter.py exemples commercial`.

**Pendant une réécriture**, si le contexte du texte correspond à un registre du corpus (`ajouter.py contextes`), lire deux ou trois exemples avec `ajouter.py exemples <contexte>` avant le premier jet. Les textes de l'auteur règlent la voix ; les textes reçus montrent seulement comment on écrit dans ce contexte.

**Si le script ne peut pas s'exécuter** (session sans terminal, comme une conversation dans l'app sans accès à l'ordinateur), le dire en une phrase et proposer la commande à lancer dans un terminal, avec le texte prêt à coller.

## Ajouter vos textes

L'utilisateur peut aussi enrichir la skill en langage courant. Quand il dit « ajoute ce mail », tape `/french-humanizer ajouter mail-envoyé` ou colle un texte en demandant de l'ajouter, Claude enregistre le texte avec :

```
python3 scripts/ajouter.py <type> fichier.txt --registre "mail pro"
python3 scripts/ajouter.py <type> - --registre "article" < texte.txt
```

| Type | Ce que c'est | Rôle |
|---|---|---|
| `mail-envoyé` | un mail écrit par l'utilisateur | voix de l'auteur |
| `texte-modèle` | tout autre texte écrit par l'utilisateur | voix de l'auteur |
| `mail-reçu` | un mail écrit par quelqu'un d'autre | exemple humain de registre |
| `texte-autre` | article, courrier reçu, document | exemple humain de registre |

Les accents sont facultatifs dans le type (`mail-envoye` fonctionne). Si le type n'est pas donné, demander lequel des quatre ; si le registre n'est pas évident, le demander aussi.

- Les textes de l'auteur servent à calibrer la voix (longueur des phrases, ponctuation, tutoiement ou vouvoiement, formules d'ouverture et de fin). `python3 scripts/ajouter.py profil` en donne le résumé chiffré.
- Les textes de tiers servent d'exemples humains d'un registre (un vrai courrier d'administration, un vrai mail de client). Ils ne sont jamais imités comme voix de l'utilisateur.
- Le script signale un texte « de l'auteur » qui cumule des motifs IA : s'il a été rédigé ou retouché par une IA, il fausserait la calibration. Le dire à l'utilisateur et proposer `python3 scripts/ajouter.py supprimer <fichier>`.
- Le corpus est stocké en local dans `~/.config/french-humanizer/corpus` (ou `FRENCH_HUMANIZER_CORPUS`), jamais dans le dépôt : des mails contiennent des données personnelles. Ne pas citer un mail de tiers dans une réécriture : on s'en inspire pour le registre, on n'en recopie pas le contenu.

## Fichiers

- `references/motifs-ia-fr.md` : les 32 motifs, classés par force, avec un avant/après original pour chacun.
- `references/registres.md` : les 42 profils de registre, avec les traits observés sur le corpus humain, les dérives typiques d'une IA et un exemple réécrit.
- `references/cadres.md` : les 13 cadres de rédaction et les 7 voix de personnages.
- `references/sources.md` : le corpus d'avant 2020 (jusqu'en 2021 pour quelques genres récents) qui a servi à établir les profils (liens, dates, ce qui en a été tiré).
- `scripts/scan.py` : repérage automatique, sans dépendance, à lancer avec Python 3.
- `scripts/nettoyer.py` : nettoyage des caractères invisibles, des espaces et de la typographie, sans dépendance.
- `scripts/ajouter.py` : ajout de textes au corpus personnel, liste, profil de voix, suppression.
