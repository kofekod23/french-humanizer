# Profils de registre

Chaque profil repose sur des textes humains publiés avant 2020, jusqu'en 2021 pour quelques genres (détail dans `sources.md`). Les traits décrits sont des observations, pas des règles : on les retrouve souvent chez les humains et rarement dans un premier jet d'IA. Les exemples réécrits sont originaux, sauf les courts fragments de décision de justice, textes officiels librement reproductibles.

Pour chaque profil : ce qu'on observe chez les humains, ce que fait une IA, ce qu'il faut viser, un avant/après.

## Sommaire

- 1. Juridique
- 2. Électronique et technique
- 3. Commentaires de code
- 4. Lettre de motivation
- 5. Courrier formel
- 6. Courrier informel
- 7. Encyclopédique (Wikipédia)
- 8. Presse sportive
- 9. Presse économique
- 10. Critique littéraire (registre soutenu)
- 11. Presse automobile
- 12. Presse buzz et insolite (registre très léger)
- 13. Dépêche d'agence (AFP)
- 14. Presse quotidienne régionale
- 15. Éditorial
- 16. Presse professionnelle B2B
- 17. Fiche produit e-commerce
- 18. Page produit de marque
- 19. README et documentation de projet
- 20. Article tech sur l'IA (actualité, et article technique de praticien)
- 21. Documentation technique
- 22. Presse hi-fi (banc d'essai)
- 23. Forum d'entraide grand public
- 24. Réclamation de consommateur (forum)
- 25. Documentation technique de fabricant
- 26. Article technique pour professionnels (normes)
- 27. Négociation tarifaire
- 28. Proposition commerciale (corpus à compléter)
- 29. Mail de remerciement après entretien (corpus à compléter)
- 30. CV junior
- 31. CV senior
- 32. Article LinkedIn de cadre (RH, finance, marketing)
- 33. Billet de développeur ou de CTO
- 34. Article produit (Product Owner, CPO)
- 35. Critique musicale (presse)
- 36. Critique de cinéma (presse)
- 37. Forum de fans (musique, cinéma)
- 38. Billet de DSI
- 39. Billet de chef de projet
- 40. Construire une roadmap (billet de responsable produit)
- 41. Post LinkedIn
- 42. Billet de veille SEO (étude commentée)

---

## 1. Juridique

**Corpus :** arrêt de la Cour de cassation, 1re chambre civile, 19 mars 2015, n° 13-28.776 (novation d'un contrat d'assurance vie). Style dit « des attendus », en vigueur jusqu'à la réforme de la rédaction des arrêts engagée en 2019, qui a introduit le style direct. Les deux styles sont humains ; repérer celui de la source et s'y tenir.

**Observé chez les humains**
- Phrases très longues, articulées par le point-virgule et la reprise en « que » : « que… ; qu'après… ; que l'administration fiscale leur a alors réclamé… ».
- Formules figées, jamais paraphrasées : « fait grief à l'arrêt de », « alors, selon le moyen », « Mais attendu que », « qu'elle en a exactement déduit », « le moyen n'est fondé en aucune de ses branches », « PAR CES MOTIFS ».
- Répétition assumée du terme technique : « rapport d'obligation » revient plusieurs fois, sans synonyme. Varier le vocabulaire serait une faute, car un synonyme pourrait désigner une autre notion.
- Références exactes et complètes : articles numérotés (« articles 1271 et 1273 du code civil »), dates en entier, juridiction d'origine.
- Aucun adjectif évaluatif, aucune emphase, aucun adverbe d'intensité. L'appréciation passe par le vocabulaire du contrôle : « pouvoir souverain d'appréciation », « exactement déduit ».
- « constitue », « emporte », « vaut » sont d'usage normal : le motif 19 ne s'applique pas ici.
- Hors décisions, la prose des praticiens (consultations, conclusions) reste sobre, au présent, avec des renvois précis et des paragraphes qui suivent un ordre logique (faits, problème, règle, application).

**Ce que fait une IA**
- Cite « la jurisprudence constante » ou « la loi » sans référence, ou invente un numéro d'article ou d'arrêt.
- Varie les termes par élégance (contrat, convention, accord, engagement dans le même paragraphe).
- Ajoute de l'emphase (« il est crucial de rappeler », « une décision majeure »), des listes à puces, une conclusion moralisante.

**À viser :** la précision et la stabilité du vocabulaire, des références exactes reprises de la source, aucune portée ajoutée. Ne jamais compléter une référence manquante : la signaler.

**Avant :**
> Cette décision majeure de la Cour de cassation vient rappeler un principe essentiel : l'ajout d'un co-souscripteur ne transforme pas fondamentalement le contrat. En effet, les juges ont considéré que l'accord initial perdurait, témoignant ainsi d'une volonté de sécurité juridique.

**Après :**
> La Cour de cassation juge que la souscription conjointe de l'épouse, en 1995, au contrat d'assurance vie souscrit par son mari en 1988 n'emporte pas novation : un rapport d'obligation complémentaire s'ajoute au premier sans l'éteindre. Le contrat conserve donc sa date de 1988 pour l'application du régime fiscal (Cass. 1re civ., 19 mars 2015, n° 13-28.776).

---

## 2. Électronique et technique

**Corpus :** fil du forum Futura-Sciences, rubrique Électronique, avril 2013, sur la chute de tension d'un régulateur LM317 ; fils plus anciens du même forum (2003 à 2007) ; fiche de montage d'alimentation variable (2006).

**Observé chez les humains**
- Messages courts, souvent une ou deux phrases. Questions directes : « et il y a quelle tension sur le point BR2 ? ».
- Chiffres partout, unités collées au nombre à la manière des électroniciens (12V, 300mA, 470µF, 220VA), ordres de grandeur avec tilde (« ~33V »), précision avouée (« de mémoire », « environ »).
- Calcul posé dans le texte, formule comprise, puis conclusion pratique : on donne C = I × dt / du, on trouve 170 µF, on conseille 470 µF « pour avoir de la marge ».
- Jargon d'atelier : condo, alim, transfo, dissipateur, découplage, « au plus près du circuit intégré ».
- Tutoiement, correction franche et sans détour : « Deux erreurs dans ton raisonnement », suivie d'une liste à tirets terminés par des points-virgules.
- Formules d'ouverture et de fin abrégées (Bjr, Salut, Cdlt, A+), fautes de frappe, signature humoristique. Le fil se clôt par le résultat mesuré et un « Merci à tous, problème résolu. »
- La prose de notice ou d'article technique est plus soignée mais garde la même logique : spécifications chiffrées d'abord, rôle de chaque composant ensuite, conseil pratique à la fin.

**Ce que fait une IA**
- Dilue le calcul dans des généralités (« le choix du condensateur est crucial pour garantir une alimentation stable et fiable »).
- Donne des valeurs sans le raisonnement, ou un raisonnement sans valeur.
- Met des titres, du gras, des émojis, et conclut sur « une alimentation performante et durable ».

**À viser :** le chiffre et l'unité avant l'adjectif, le calcul visible, la marge justifiée, le conseil d'atelier concret. Sur un forum, un ton direct ; dans une notice, la même concision avec une typographie soignée (espace entre nombre et unité : 12 V).

**Avant :**
> Le condensateur de filtrage joue un rôle absolument essentiel dans la stabilité de votre alimentation. Un dimensionnement inadapté peut entraîner des chutes de tension significatives. Il est donc crucial de choisir une valeur suffisamment élevée afin de garantir des performances optimales.

**Après :**
> Ton 47 µF est bien trop faible. Il te faut 15 V minimum à l'entrée du LM317 (12 V plus 3 V de chute), tu as environ 33 V après le pont, donc tu peux tolérer 18 V d'ondulation. Sous 0,3 A pendant 10 ms : C = 0,3 × 0,01 / 18 ≈ 170 µF. Mets 470 µF pour la marge, plus 100 nF soudé au plus près de la sortie du régulateur.

---

## 3. Commentaires de code

**Corpus :** code source Python d'OpenFisca France, version 24.0.0 (2018), modèle socio-fiscal maintenu par des développeurs francophones. Environ 2 900 lignes de commentaires, longueur médiane 35 caractères.

**Observé chez les humains**
- Commentaires courts, souvent sans verbe ou à l'impératif implicite : « Plus-values mobilières brutes (avant abattement) ».
- Le « on » de l'équipe pour décrire la démarche : « On prend en compte… », « On projette les revenus du foyer fiscal seulement sur le déclarant principal », « On fait l'hypothèse que… ».
- Le commentaire dit pourquoi ou dans quelle limite, pas ce que fait la ligne : « Attention ! Ne fonctionne pas pour les enfants du même âge (typiquement les jumeaux…) ».
- Marqueurs de travail en cours : TODO, FIXME, « à vérifier », avec la date ou la source (« Cette formule a seulement été vérifiée jusqu'au 2015-12-31 », « cf. art. 156 du CGI »).
- Abréviations du domaine (nb, PAC, CF, CGI), mélange naturel français et anglais, fautes de frappe et accents parfois oubliés.

**Ce que fait une IA**
- Paraphrase le code : « # Initialisation de la variable total à zéro ».
- Ouvre chaque docstring par « Cette fonction permet de… », remplit Args/Returns même pour une fonction triviale, ajoute des émojis et un ton enthousiaste.
- Ne signale ni les hypothèses, ni les cas non gérés, ni la source de la règle.

**À viser :** commentaire bref, sur l'intention, l'hypothèse, la limite connue ou la source ; rien sur ce que le code montre déjà. Docstring seulement quand l'interface n'est pas évidente. Ne pas ajouter de fautes : on garde l'orthographe correcte, on garde le ton.

**Avant :**
```python
def nb_enfants_a_charge(foyer):
    """
    Cette fonction permet de calculer de manière efficace le nombre d'enfants à charge.

    Args:
        foyer: Le foyer fiscal à analyser.
    Returns:
        int: Le nombre d'enfants à charge.
    """
    # Initialisation du compteur à zéro
    total = 0
    # Parcours de chaque personne du foyer
    for p in foyer.personnes:
        # Vérification si la personne est un enfant à charge
        if p.age < 18 or (p.age < 21 and p.etudiant):
            total += 1
    return total
```

**Après :**
```python
def nb_enfants_a_charge(foyer):
    # Au sens fiscal : moins de 18 ans, ou moins de 21 ans s'il poursuit ses études.
    # TODO : rattachement jusqu'à 25 ans pour les étudiants, non géré.
    return sum(1 for p in foyer.personnes
               if p.age < 18 or (p.age < 21 and p.etudiant))
```

Les seuils d'âge et la limite non gérée doivent venir du code ou de l'auteur ; on ne les invente pas.

---

## 4. Lettre de motivation

**Corpus :** brouillon de candidature spontanée soumis à relecture sur le forum Droit-Finances de CommentÇaMarche (fil clos en décembre 2012) et conseils des intervenants ; dossier ANPE « Exemples de lettres de motivation » (2003), 23 lettres complètes de débutants et de profils expérimentés (réponses à annonce, candidatures spontanées avec ou sans CV, lettres sur recommandation).

**Observé chez les humains**
- Plan classique en trois temps : situation actuelle, intérêt pour l'entreprise, compétences, puis demande d'entretien.
- Formules d'usage sincères mais toutes faites : « je me permets de vous proposer ma candidature », « je reste à votre entière disposition », formule de politesse complète.
- Défauts humains typiques : phrases longues, répétition d'un mot fétiche (ici « véritable »), compétences listées sans réalisation concrète, quelques fautes d'accord. Ce sont ces défauts que relèvent les relecteurs, avec un conseil récurrent : une accroche de quatre ou cinq lignes au plus, du concret.
- Dans les lettres de l'ANPE, l'accroche varie selon le cas : référence à l'annonce reprise point par point, observation sur l'entreprise (un article de presse professionnelle sur sa croissance, son nom vu dans des rapports), nom de la personne qui recommande, ou même une remarque personnelle (passer tous les jours devant la pépinière à vélo).
- Les profils expérimentés donnent des faits : années d'expérience, machines ou logiciels maîtrisés, taille d'équipe encadrée, chiffre d'affaires, types de chantiers ; certains passent en liste à puces pour leurs compétences ou leurs réalisations, voire en mots-clés repris de l'annonce.
- La fin annonce presque toujours une relance précise (« je vous appellerai dans une semaine », « dans quinze jours ») avant la formule de politesse classique.
- Quelques lettres osent un ton inhabituel (carte de quelques lignes, humour d'un chauffeur routier) : le registre suit la personne et le poste.
- Ce qui sonne humain dans une bonne lettre : un fait vérifiable (un chiffre, un projet, un nom de produit de l'entreprise), une raison personnelle et précise de postuler, une seule qualité démontrée plutôt que cinq affirmées.

**Ce que fait une IA**
- Accumule les qualités en triade (« rigoureux, dynamique et passionné »), « fort de mon expérience », « convaincu que mon profil saura répondre à vos attentes », « rejoindre une entreprise innovante », « relever de nouveaux défis ».
- Flatte l'entreprise en termes génériques applicables à n'importe laquelle.
- Garde une longueur et un rythme parfaitement réguliers, sans aspérité.

**À viser :** moins d'adjectifs, plus de faits ; une phrase qui ne pourrait être envoyée qu'à cette entreprise ; formules d'usage brèves et correctes. Si les faits manquent, demander à l'auteur ses réalisations plutôt que les inventer.

**Avant :**
> Passionné par le digital et fort d'une solide expérience, je suis convaincu que mon profil dynamique et rigoureux saura répondre à vos attentes. Rejoindre une entreprise aussi innovante que la vôtre serait pour moi une véritable opportunité de relever de nouveaux défis.

**Après :**
> Depuis trois ans, je gère la fiche produit de 4 000 références chez un distributeur de matériel électrique ; j'y ai réduit d'un tiers le taux de retours liés à des descriptions erronées. Votre catalogue professionnel pose le même problème à plus grande échelle, et c'est sur ce point que je voudrais vous être utile.

(Les chiffres de l'exemple illustrent la forme ; dans un vrai texte, ils viennent de l'auteur.)

---

## 5. Courrier formel

**Corpus :** modèles de lettres administratives et de locataire publiés en ligne (Documentissime, page modifiée en octobre 2014 ; modèles de résiliation et de demande de travaux), conventions de la correspondance administrative française.

**Observé chez les humains**
- Bloc expéditeur, bloc destinataire, lieu et date (« À Paris, le 3 mars 2017 »), mention d'envoi (« Lettre recommandée avec accusé de réception »), ligne « Objet : » courte et factuelle, références du dossier.
- Appel « Madame, Monsieur, » ou titre précis, suivi d'une virgule.
- Un paragraphe par idée : les faits datés, le fondement (texte cité exactement : « article 6 de la loi n° 89-462 du 6 juillet 1989 »), la demande formulée avec un délai, les pièces jointes.
- Phrases complètes, ton neutre, aucune émotion affichée même dans un litige ; la fermeté passe par la précision et le délai.
- Formule de politesse complète qui reprend l'appel : « Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées. »

**Ce que fait une IA**
- Dilue la demande dans des politesses et des émotions (« J'espère sincèrement que vous comprendrez ma situation »).
- Cite le droit de façon vague (« conformément à la législation en vigueur ») ou ajoute des menaces sans fondement.
- Transforme la lettre en liste à puces, mélange « Cordialement » et formule longue.

**À viser :** faits, fondement exact s'il est fourni, demande, délai, pièces. Une seule formule de politesse, classique. Ne jamais ajouter une référence légale que l'auteur n'a pas donnée : proposer de la vérifier.

**Avant :**
> Je me permets de vous contacter car je rencontre actuellement un problème très préoccupant dans mon logement. En effet, une fuite importante impacte fortement mon quotidien. J'espère sincèrement que vous pourrez intervenir rapidement afin de trouver une solution adaptée. Cordialement.

**Après :**
> Madame, Monsieur,
>
> Depuis le 12 février, une fuite sous l'évier de la cuisine du logement que je loue au 4, rue des Lilas endommage le meuble et le parquet. Je vous en ai informé par téléphone le 14 février, sans suite à ce jour.
>
> Je vous demande de faire procéder à la réparation dans un délai de quinze jours à compter de la réception de ce courrier. Vous trouverez ci-joint trois photos datées.
>
> Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées.

(Dates et adresse : à reprendre de l'auteur.)

---

## 6. Courrier informel

**Corpus :** fil « Modèle de mot pour prévenir les voisins » du forum CommentÇaMarche (dernière réponse en juillet 2011), commentaires de LinuxFr.org sur la sortie de Grammalecte 0.2.

**Observé chez les humains**
- Phrases courtes, exclamations, questions, points de suspension. Abréviations familières (« anniv' », « lol », « merci d'avance »).
- Humour et ironie : le décalage entre une formule guindée et un message trivial fait rire ; on taquine (« Au pif ? »).
- Typographie relâchée : minuscule en début de message, espaces avant la ponctuation irréguliers, accents parfois oubliés. Pas d'émojis dans ces fils anciens, quelques smileys texte.
- Fin abrupte ou signature au prénom seul ; « Cordialement » apparaît mais sonne déjà formel.
- Un mot aux voisins réussi : court, signé, concret (quoi, quand, jusqu'à quelle heure), une excuse simple et une touche d'humour.

**Ce que fait une IA**
- Écrit un message amical avec la structure d'un courrier formel : accroche chaleureuse, trois paragraphes équilibrés, remerciement final appuyé.
- Accumule les formules affectueuses génériques (« J'espère que tu vas bien et que tout se passe à merveille de ton côté ! »), les émojis, les points d'exclamation à chaque phrase.

**À viser :** un détail précis par paragraphe, des phrases de longueur très variable, des digressions possibles, une fin brève (« Bises », « À plus », le prénom). Garder la typographie de l'auteur si elle est relâchée, sans y ajouter de fautes.

**Avant :**
> Chers voisins, j'espère que vous allez bien ! 😊 Je tenais à vous informer que j'organise une petite fête samedi soir pour célébrer mon anniversaire. Il est possible qu'il y ait un peu de bruit, et je m'en excuse par avance. N'hésitez surtout pas à venir me voir si cela vous dérange ! Merci infiniment pour votre compréhension 🙏

**Après :**
> Bonjour à tous,
> Samedi soir je fête mes 30 ans à la maison, ça risque de faire un peu de bruit jusque vers 1 h. Désolée d'avance ! Si ça devient pénible, sonnez au 3e gauche, je baisserai. Et si vous voulez passer boire un verre, la porte est ouverte.
> Claire

(Âge, heure, étage et prénom : à reprendre de l'auteur.)

---

# Presse et encyclopédie : du plus léger au plus soutenu

Les six profils suivants couvrent la presse et l'encyclopédie. Ils vont du registre le plus familier (buzz) au plus soutenu (critique littéraire). Repérer d'abord où se situe le texte sur cette échelle : une IA écrit presque tout au même niveau moyen, poli et neutre, alors qu'un journaliste humain s'ancre nettement à un bout ou à l'autre.

| Niveau | Registre | Marque principale |
|---|---|---|
| Très léger | 12. Presse buzz et insolite | Phrases courtes, interpellation, titres-blagues |
| Léger | 8. Presse sportive | Surnoms, métaphores, minutes entre parenthèses |
| Courant | 11. Presse automobile | Fiche technique chiffrée, comparaison aux rivales |
| Courant soutenu | 9. Presse économique | Chiffre, comparaison, nuance, explication du jargon |
| Neutre documenté | 7. Encyclopédique | Dates, chiffres, références, aucune adresse au lecteur |
| Soutenu | 10. Critique littéraire | Syntaxe travaillée, verdict assumé, citations commentées |

---

## 7. Encyclopédique (Wikipédia)

**Corpus :** article « Citroën DS » de Wikipédia en français, version du 3 avril 2019 (oldid 158110069).

**Observé chez les humains**
- Densité factuelle très forte : dates précises (« le 7 octobre 1955 »), chiffres de production, cylindrées, puissances en ch SAE et ch DIN, prix d'enchères, noms propres à chaque phrase.
- Phrases longues, chargées de parenthèses et d'incises qui ajoutent une précision (« (uniquement les deux premières années) »), énumérations interminables séparées par des virgules ou des points-virgules.
- Présent de narration dominant, avec des passages au futur historique et au passé simple selon les contributeurs : le texte n'est pas homogène, car plusieurs mains l'ont écrit.
- Appels de note après les faits, références datées (périodiques, ouvrages avec ISBN et pages).
- Le neutre n'est pas parfait : l'article humain laisse passer quelques jugements (« splendide », « révolutionnaire », « incontournable ») et même « Il convient d'ajouter ». Ces mots existent donc chez les humains ; ce qui signe l'IA, c'est leur accumulation sans faits autour.
- Sections inégales : certaines très fouillées, d'autres réduites à une liste. Pas de conclusion, l'article s'arrête sur la dernière section.

**Ce que fait une IA**
- Équilibre artificiellement les sections, ajoute une introduction et une conclusion qui résument.
- Remplace les faits par de la portée (« un symbole intemporel de l'innovation française »), multiplie les participes de clôture (« …, témoignant de son influence durable »).
- Cite « de nombreux experts » au lieu de la source précise.

**À viser :** un fait vérifiable par phrase, la source après le fait, aucun résumé de portée. On garde les parenthèses de précision. On ne neutralise pas un jugement s'il est attribué à une source.

**Avant :**
> La Citroën DS est une automobile emblématique qui a profondément marqué l'histoire de l'industrie automobile française. Véritable symbole d'innovation, elle témoigne du génie technique de son époque et continue de fasciner les passionnés du monde entier.

**Après :**
> La Citroën DS est produite de 1955 à 1975. Présentée au salon de Paris le 7 octobre 1955, elle reçoit 12 000 commandes dès la première journée. Elle est la première voiture de série à généraliser une centrale hydraulique pour la direction, le freinage et la suspension.

---

## 8. Presse sportive

**Corpus :** article de Maxifoot sur les meilleurs joueurs de Ligue 1, 29 novembre 2004.

**Observé chez les humains**
- Alternance très marquée : longues phrases descriptives, puis formule courte et percutante, parfois exclamative.
- Jargon technique du jeu (reprise, demi-volée, double parade, arrêts de jeu, passe décisive) et métaphores (avancer « inexorablement », jouer « sous l'éteignoir »).
- Surnoms et périphrases pour éviter de répéter le nom : un joueur devient « le géant suédois », un milieu infatigable « le petit homme aux trois poumons », une équipe ses habitants (« les Istréens »).
- Minutes entre parenthèses (« (5e) »), âge et club entre parenthèses à la présentation du joueur, abréviations (pts, L1), ordinaux (16e).
- Ton engagé, élogieux ou ironique ; le journaliste prend parti.

**Ce que fait une IA**
- Raconte le match de façon neutre et équilibrée, sans parti pris ni image.
- Abuse de « véritable démonstration », « performance XXL », « au terme d'un match à suspense », et conclut par une morale sur l'esprit d'équipe.

**À viser :** le fait de jeu précis (qui, quelle minute, quel geste), une image de journaliste par paragraphe au plus, un avis tranché, la périphrase pour varier les noms.

**Avant :**
> Au terme d'un match riche en émotions, Saint-Aubin s'est imposé grâce à une véritable démonstration collective. Cette victoire témoigne de la solidité retrouvée de l'équipe, qui confirme ainsi son statut de prétendant au titre.

**Après :**
> Saint-Aubin a tué le match en dix minutes. Morel ouvre sur coup franc (12e), Diallo double la mise d'une frappe croisée (21e). Derrière, Ferrand n'a eu qu'un arrêt à faire. Les Albins restent à trois points du leader.

(Club et joueurs fictifs. Dans un vrai texte, noms et minutes viennent de la source.)

---

## 9. Presse économique

**Corpus :** article de La finance pour tous sur les bénéfices du CAC 40, 29 mars 2018 (vulgarisation économique).

**Observé chez les humains**
- Chapeau court qui donne le chiffre principal et sa cause, puis corps en intertitres qui vont de la donnée au contexte puis à l'interprétation.
- Chiffres en notation française : virgule décimale, espace avant % (« 24 % »), « milliards d'euros » en toutes lettres, comparaison systématique avec une année antérieure.
- Jargon employé puis expliqué dans la phrase suivante (bénéfice net cumulé, marge, dividende).
- Nuance explicite : la bonne nouvelle est « à relativiser », les profits restent sous leur niveau d'avant 2008.
- Pas de conclusion formelle : l'article finit sur un dernier point d'analyse.

**Ce que fait une IA**
- Parle de « dynamique positive », de « résilience », de « contexte économique incertain » sans chiffre.
- Donne un chiffre sans point de comparaison, ou un pourcentage sans base.
- Clôt sur une perspective générale (« l'avenir dira si cette tendance se confirme »).

**À viser :** chiffre, base de comparaison, cause, limite. Une phrase d'explication pour chaque terme technique si le lectorat est grand public ; aucune pour un lectorat spécialisé.

**Avant :**
> Le groupe Vernet affiche une dynamique particulièrement positive, témoignant de leur remarquable résilience dans un contexte économique en constante évolution. Cette performance solide ouvre des perspectives encourageantes pour l'avenir.

**Après :**
> Le groupe Vernet a dégagé 412 millions d'euros de bénéfice net en 2017, 18 % de plus qu'en 2016. La hausse est à relativiser : en 2007, avant la crise, il gagnait davantage.

(Entreprise et chiffres fictifs. Dans un vrai texte, ils viennent de la source.)

---

## 10. Critique littéraire (registre soutenu)

**Corpus :** supplément « Des livres » du quotidien Le Monde, 2 septembre 2005 (rentrée littéraire).

**Observé chez les humains**
- Grande variété de longueur : périodes longues à incises et subordonnées, puis phrase nominale sèche qui tranche (un « Pas de quoi s'attarder. » après un paragraphe ample).
- Syntaxe travaillée : inversions (« Dans leur cohorte dispersée, on signale… »), points-virgules pour opposer, subjonctif dans les tournures de nuance.
- Vocabulaire soutenu, métaphores filées, mais touches familières ou ironiques volontaires qui empêchent la pompe.
- Verdict assumé (« un bon roman », « un livre rarissime ») ou réserve précise (« on aurait préféré… »), jamais un éloge générique.
- Citations du livre, parfois longues, suivies d'un commentaire qui en tire le sens.
- Attaque vive (« Lire Houellebecq, enfin. ») et chute sur une image qui prolonge la lecture.

**Ce que fait une IA**
- Accumule les qualificatifs creux : « une plume ciselée », « un récit poignant », « une œuvre puissante qui interroge notre rapport au monde », « une lecture incontournable ».
- Ne cite pas le texte, ou le cite sans le commenter.
- Garde un rythme régulier, sans phrase courte qui tranche, et conclut par une recommandation de lecture.

**À viser :** une thèse sur le livre dès l'attaque, une citation courte commentée, un vrai reproche ou un vrai éloge précis, des ruptures de rythme. Le registre soutenu n'interdit pas une phrase de quatre mots ; il les rend plus efficaces.

**Avant :**
> Dans ce roman poignant, l'auteur nous offre un récit puissant qui interroge avec finesse notre rapport à la mémoire. Servi par une plume ciselée, ce texte bouleversant s'impose comme une lecture incontournable de cette rentrée littéraire.

**Après :**
> Le narrateur oublie tout, sauf ce qu'il voudrait oublier : c'est le ressort du livre, et l'auteur le tend jusqu'à la dernière page sans jamais l'expliquer. On regrette le chapitre central, trop long, où la phrase s'écoute. Le reste tient.

---

## 11. Presse automobile

**Corpus :** dossier de L'argus sur le Peugeot 3008 de deuxième génération (publié en mai 2014, mis à jour en février 2016) ; essai du Peugeot 3008 (2009-2016) sur Fiches-Auto.fr.

**Observé chez les humains**
- Fiche technique dans le texte : cylindrée en cm³ (1 199 cm³), puissance en ch, plateforme (EMP2), boîte (automatique à convertisseur, six rapports), dimensions en mètres (4,40 m contre 4,37 m), chiffres de ventes arrondis.
- Comparaison systématique avec la gamme maison et les concurrentes, citées par leur nom.
- Ton informatif avec un avis : on salue un point fort, on relève un point faible, souvent avec une réserve modérée (« perfectible », « rien de très grave »).
- Chez l'essayeur passionné : « on » et « vous », expressions familières (« crapahuter », « prendre son pied »), points de suspension, liste qualités et défauts en fragments, verdict final qui laisse sa part au goût.
- Jeux de mots surtout dans les intertitres (« Près du corps »), rarement dans le titre.

**Ce que fait une IA**
- Parle de « design audacieux », « habitacle raffiné », « expérience de conduite dynamique », « motorisations performantes » sans chiffre.
- Ne nomme pas les concurrentes, ou toutes à la fois sans comparaison réelle.

**À viser :** le chiffre et l'unité, la rivale nommée, un défaut réel, un verdict. Les intertitres peuvent jouer sur les mots, le corps du texte reste précis.

**Avant :**
> Avec son design audacieux et son habitacle raffiné, le nouveau SUV offre une expérience de conduite dynamique et confortable. Ses motorisations performantes et efficientes en font un choix idéal pour les familles modernes.

**Après :**
> Le Kerval gagne 8 cm en longueur (4,45 m) et reprend la plateforme de la berline de la marque. Le coffre atteint 520 litres, autant que ses deux principales rivales. Le trois-cylindres de 130 ch suffit en ville mais s'essouffle à pleine charge sur autoroute.

(Modèle et données fictifs. Dans un vrai texte, chiffres et rivales nommées viennent de la source.)

---

## 12. Presse buzz et insolite (registre très léger)

**Corpus :** article de Demotivateur sur les titres de presse les plus drôles de 2015 (16 novembre 2015) ; article de L'Avenir (Belgique) sur les pires selfies de 2015 (13 décembre 2015).

**Observé chez les humains**
- Phrases courtes, souvent de 8 à 15 mots, paragraphes d'une à trois phrases.
- Expressions idiomatiques (« tirer le portrait », « en prendre pour son grade »), vocabulaire courant, peu ou pas de technique.
- Interpellation directe du lecteur (« vous »), « nous » éditorial, rappel des articles précédents.
- Humour par les intertitres-blagues (« Souriez, ça vient d'exploser ! », « Direction la prison ») plus que par le corps du texte ; ironie légère, pas méchante.
- Points d'exclamation surtout dans les titres et intertitres. Pas d'émojis dans ces articles de 2015.
- Liste numérotée, chaque entrée réduite à son anecdote ; aucune conclusion, l'article finit sur le dernier exemple ou un renvoi.

**Ce que fait une IA**
- Met des émojis partout, un point d'exclamation à chaque phrase, des « Accrochez-vous ! », « Vous n'allez pas en croire vos yeux ! ».
- Ajoute une introduction qui annonce la liste et une conclusion qui invite à commenter et partager.

**À viser :** l'anecdote d'abord, la blague dans l'intertitre, des phrases très courtes, un « vous » naturel, et on s'arrête quand c'est fini.

**Avant :**
> Accrochez-vous, car voici les selfies les plus fous de l'année ! 😱 Vous n'allez tout simplement pas en croire vos yeux ! Découvrez sans plus attendre notre sélection incroyable qui va vous faire rire aux éclats ! 🤣

**Après :**
> **Direction la prison**
> Il a posé tout sourire devant la vitrine qu'il venait de casser. La photo a fait le tour de Facebook, puis du commissariat.

(Anecdote à reprendre de la source.)

---

# Information, opinion, commerce et documentation

Onze profils de plus, pour les textes qu'on rencontre le plus souvent au travail : informer (dépêche, presse régionale), convaincre (éditorial), vendre (fiche produit, page de marque), expliquer à des pros (presse B2B, article tech) documenter (README, documentation technique), tester (presse hi-fi) et s'entraider (forum). Corpus daté de 2021 au plus tard, avant la diffusion des assistants de rédaction grand public (fin 2022).

**Leçon commune.** Plusieurs motifs du catalogue apparaissent chez les humains de ce corpus : « pas X, mais Y » et chute en fragments dans un éditorial du Monde, triades et phrases nominales dans une page Apple, hyperboles en série dans un texte constructeur de 2013. Ce qui distingue l'humain : le procédé est rare, il porte un fait ou un chiffre précis, et il est propre à son sujet. Une IA l'applique partout, à vide, et de façon interchangeable.

---

## 13. Dépêche d'agence (AFP)

**Corpus :** dépêche AFP reprise par Le Figaro.fr, 16 juin 2017, sur une voiture chargée de bouteilles de gaz à Chasse-sur-Rhône (Isère).

**Observé chez les humains**
- Pyramide inversée : la première phrase dit qui, quoi, où, et finit par l'attribution (« a annoncé la préfecture »).
- Attribution systématique par des verbes neutres : a déclaré, a annoncé, a dit, a précisé. Le titre et la fonction de la personne citée sont donnés à la première mention.
- Citations courtes entre guillemets, insérées dans la phrase, souvent des fragments de déclaration officielle.
- Chiffres exacts (14 bouteilles de 13 kg, « vers 13h30 », « plus d'une centaine de gendarmes »), lieux situés pour un lecteur extérieur (« entre Vienne et Lyon sur les bords du Rhône »).
- Aucun adjectif de jugement, aucune conclusion : le dernier paragraphe donne le contexte chronologique, puis le texte s'arrête.

**Ce que fait une IA**
- Ouvre par le contexte ou l'émotion (« Une scène pour le moins inquiétante s'est déroulée… »), retarde le fait.
- Remplace l'attribution par des formules vagues (« selon les autorités », « d'après plusieurs sources »).
- Termine par une réflexion (« Cet événement rappelle l'importance de la vigilance… »).

**À viser :** fait principal et source dans la première phrase, une attribution par information, chiffres exacts, fin sur le contexte.

**Avant :**
> Une scène pour le moins inquiétante a secoué la petite commune de Valbrune ce vendredi. En effet, un véhicule suspect a mobilisé de nombreux moyens, soulignant ainsi la vigilance accrue des autorités dans un contexte sensible.

**Après :**
> Un véhicule contenant six bidons d'essence a été découvert vendredi à Valbrune (Drôme), entraînant l'évacuation de la gare pendant deux heures, a annoncé la préfecture. Son propriétaire a été placé en garde à vue, a précisé le parquet de Valence.

(Commune et faits fictifs.)

---

## 14. Presse quotidienne régionale

**Corpus :** rubrique faits divers du Journal du Gers, 30 août 2016.

**Observé chez les humains**
- Brèves d'une ou deux phrases, chacune ouverte par le nom de la commune en capitales.
- Empilement des circonstances : jour (« dimanche 28 août »), moment, lieu-dit ou quartier, intervenants (gendarmes, pompiers).
- Âges donnés seulement quand ils éclairent le fait (le conducteur de 21 ans, les randonneurs de 69 et 71 ans).
- Passé composé pour les faits, présent pour l'enquête en cours, futur pour la suite judiciaire.
- Vocabulaire administratif et de gendarmerie (préjudice, maîtrisé, convoqué), ton sobre, avec parfois une exclamation dans un récit de sauvetage.

**Ce que fait une IA**
- Écrit un paragraphe là où il faut une brève, ajoute de l'émotion et une morale (« un rappel que la prudence reste de mise sur nos routes »).
- Oublie le lieu précis ou la date, qui sont l'essentiel pour un lecteur local.

**À viser :** commune, date, lieu précis, fait, intervenants, suite. Une à trois phrases.

**Avant :**
> Un accident spectaculaire a eu lieu ce week-end dans notre belle région. Fort heureusement, grâce à l'intervention rapide et efficace des secours, le pire a pu être évité. Une piqûre de rappel sur l'importance de la prudence au volant.

**Après :**
> SAINT-ORENS. Dimanche vers 2 heures, une voiture conduite par un homme de 23 ans a quitté la route au lieu-dit Le Pradel et fini dans un fossé. Légèrement blessé, il a été conduit à l'hôpital d'Auch. Les gendarmes ont ouvert une enquête.

(Faits fictifs.)

---

## 15. Éditorial

**Corpus :** éditorial du Monde, « Brexit, dur ou doux, mais rapide », 14 juin 2017.

**Observé chez les humains**
- La thèse est posée dès le premier paragraphe et répétée sous des formes différentes jusqu'à la fin.
- Faits datés au service de l'argument : article 50, 29 mars 2019, référendum du 23 juin 2016, ouverture des négociations le 19 juin.
- Procédés rhétoriques assumés : questions, images (« larguer les amarres », « la falaise »), comparaison familière (payer son solde comme quand on quitte une copropriété), énumération en « D'abord… Ensuite… Enfin… ».
- On y trouve un « Il n'est pas question de… mais de… », un « on » éditorial (« On continue de penser que… ») et une chute en fragments (« Et partir. Vite. »). Ces motifs IA sont ici humains, parce qu'ils sont rares, qu'ils portent la thèse et qu'ils arrivent après les faits.
- Tirets d'incise et anglicismes entre guillemets avec leur traduction.

**Ce que fait une IA**
- Équilibre le pour et le contre sans trancher, ou tranche sans fait daté.
- Multiplie les chutes et les « pas X, mais Y » dans chaque paragraphe, et finit sur une généralité (« L'avenir nous le dira »).

**À viser :** une thèse claire, des faits datés qui la portent, un ou deux procédés forts au maximum, une fin qui reprend la thèse. Si l'auteur ne veut pas de tirets, les incises passent entre virgules ou parenthèses.

**Avant :**
> Le débat sur le télétravail soulève des questions essentielles. D'un côté, il offre une flexibilité appréciable ; de l'autre, il comporte des risques. Ce n'est pas seulement une question d'organisation, c'est une question de société. L'avenir dira quel modèle s'imposera.

**Après :**
> Le télétravail n'a pas besoin d'une loi de plus, il a besoin de règles d'entreprise écrites. Depuis mars, la moitié des salariés de bureau travaillent de chez eux sans savoir à quelle heure ils peuvent couper leur téléphone. Que chaque employeur publie ses horaires de joignabilité. Et s'y tienne.

(Chiffre fictif.)

---

## 16. Presse professionnelle B2B

**Corpus :** article du Journal du Net, rubrique DSI, sur le volume de données numériques prévu pour 2020, mis à jour le 19 juin 2017.

**Observé chez les humains**
- Chapeau qui donne le chiffre et la source en deux phrases (« C'est ce que montre cette infographie de notre partenaire »).
- Conditionnel pour les projections (« pourrait atteindre », « devraient renvoyer »), « Soit » pour convertir ou comparer (« soit 44 milliards de téraoctets », « Soit une hausse de 10 points comparé à 2013 »).
- Source précise de l'estimation (étude d'un cabinet nommé), base de comparaison datée.
- Jargon du secteur sans explication (mégadonnées, systèmes embarqués, terminaux mobiles), anglicismes courants (« digitales »), « Hexagone » pour la France. Typographie parfois relâchée (« 27% » sans espace).
- Article court, sans conclusion, suivi d'un renvoi vers un autre article.

**Ce que fait une IA**
- « Dans un contexte de transformation digitale accélérée, les entreprises font face à des défis majeurs… » sans un chiffre.
- Explique le jargon à un lectorat qui le connaît, conclut par des recommandations génériques.

**À viser :** chiffre, source, comparaison, conditionnel pour les projections ; pas d'explication de ce que le lecteur pro sait déjà ; s'arrêter quand l'information est donnée.

**Avant :**
> À l'heure où la transformation digitale s'accélère, la cybersécurité s'impose comme un enjeu majeur pour les entreprises. Face à des menaces toujours plus sophistiquées, il est essentiel d'adopter une approche proactive et globale.

**Après :**
> 38 % des PME françaises ont subi au moins une attaque par rançongiciel en 2019, selon le baromètre annuel du cabinet Ortalis. Soit huit points de plus qu'en 2018. Les sauvegardes hors ligne restent rares : 21 % des répondants en disposent.

(Cabinet et chiffres fictifs.)

---

## 17. Fiche produit e-commerce

**Corpus :** fiches LDLC.com archivées : écran Samsung 23 pouces SyncMaster S23C650D (référencé en juin 2013, page de février 2014, avec trois avis clients) et SSD SanDisk Plus 240 Go (février 2018).

**Observé chez les humains**
- Deux voix très différentes sur la même page.
  - **Le texte constructeur**, souvent traduit de l'anglais : impératifs en série (« Optimisez », « Profitez », « Testez »), hyperboles (« explosion de couleurs », « Avec ce moniteur, plus besoin de PC ! »), slogans en triade (« Performance, vitesse et silence ! »), et des incohérences humaines : unités mélangées (530 MB/S puis 530 Mb/S, °F avant °C), consommation en veille annoncée à 0,1 W dans le texte et 0,3 W dans la fiche technique.
  - **La fiche technique** : liste de champs normalisés, chiffres exacts, unités (cd/m², ms, mm, kg).
  - **Les avis clients** : concrets et datés par l'usage (« Voici une semaine que j'ai reçu cet écran »), abréviations (« temps de rép. », « pb »), « Bémols : » suivi de griefs précis (câble d'alimentation d'un mètre, trop court).
- Le marketing creux existait donc avant l'IA. Ce qui le rendait lisible : il s'appuyait sur une fiche technique précise juste en dessous.

**Ce que fait une IA**
- Produit un texte lisse et cohérent, sans aucune spécification : « Découvrez un écran au design élégant, idéal pour le travail comme pour les loisirs. Que vous soyez professionnel ou gamer… »
- Met des listes à étiquettes en gras (« **Design :** », « **Performance :** »), un paragraphe final d'appel à l'achat.

**À viser :** chaque bénéfice adossé à une caractéristique chiffrée (« angle de vision de 178° », « pied réglable en hauteur et pivot »), une phrase sur l'usage réel, pas de « Que vous soyez… ou… ». On n'imite pas les incohérences ni les fautes : on garde la précision.

**Avant :**
> Découvrez cet écran au design élégant et moderne, idéal pour le travail comme pour les loisirs. Que vous soyez professionnel ou passionné de jeux vidéo, il saura répondre à toutes vos attentes grâce à sa qualité d'image exceptionnelle.

**Après :**
> Dalle IPS de 24 pouces en 1920 x 1080, angles de vision de 178° : les couleurs ne virent pas quand on se penche. Le pied monte de 13 cm et pivote en mode portrait, pratique pour relire un long document. Câble HDMI fourni, pas de câble DisplayPort.

(Modèle et caractéristiques fictifs ; dans une vraie fiche, tout vient de la fiche technique.)

---

## 18. Page produit de marque

**Corpus :** page iPhone 12 d'apple.com/fr, archivée le 14 novembre 2020.

**Observé chez les humains**
- Accroches en phrases nominales et en triades (« Si petit. Si léger. Si puissant. »), jeux de mots (« Basculez du côté obscur » pour le mode Nuit, « H2O ? Ok. »), clins d'œil anglais (« Hello, OLED. »).
- Chaque slogan est immédiatement suivi d'un chiffre précis : 27 % de lumière en plus, résistance aux chutes multipliée par quatre, 2 Gbit/s, 11 % plus fin, 15 % plus petit, 16 % plus léger, renvois en note.
- Humour situé et concret (une vidéo Dolby Vision « très pratique lorsque votre chien vous fera pleurer de rire, ou d'émotion »).
- Vouvoiement, « nous » de la marque, tirets d'incise.

**Ce que fait une IA**
- Reprend la forme (fragments, triades, « Découvrez ») sans le chiffre ni la blague spécifique : « Puissant. Élégant. Intuitif. Découvrez une expérience révolutionnaire. »

**À viser :** si l'on garde un slogan en fragments, il doit être lié au produit (jeu de mots sur la fonction) et suivi d'un chiffre vérifiable. Sinon, une phrase simple vaut mieux.

**Avant :**
> Puissant. Élégant. Intuitif. Découvrez une expérience révolutionnaire qui redéfinit les standards de la mobilité moderne.

**Après :**
> Neuf heures d'autonomie. Assez pour l'aller-retour Paris-Marseille, film compris. La batterie de 4 500 mAh se recharge à moitié en vingt minutes.

(Produit et chiffres fictifs.)

---

## 19. README et documentation de projet

**Corpus :** README de jours-feries-france (Etalab, version 0.6.0 publiée sur PyPI le 8 mai 2020) et de pygrammalecte (version 0.1.0, 31 juillet 2020) ; commentaires d'OpenFisca France 48.0.0 (4 juillet 2019), en complément du profil 3.

**Observé chez les humains**
- Une phrase pour dire ce que fait le projet (« Cette librairie calcule les jours fériés en France »), une précision honnête sur ce qu'il n'est pas (« ce projet n'est pas Grammalecte, mais un « wrapper » »).
- Sections courtes et fonctionnelles : Installation, Usage ou Utilisation, Zones disponibles, Données, Sources. Pas de section « Pourquoi ce projet ? » ni « Fonctionnalités clés ».
- Exemples de code commentés en français à l'intérieur du bloc (« # Obtenir les jours fériés pour une année, pour la métropole »), avec le résultat attendu en commentaire (« # -> True »).
- Exemples drôles ou bricolés (« texte_bidon », phrases avec fautes volontaires pour tester le correcteur).
- Petites fautes et anglicismes (« librairie » pour bibliothèque, « fortement recommandé » mal accordé), lien vers la source officielle des données.
- Commentaires de code qui posent des questions ouvertes (« donc faut-il les nommer caseH1, caseH2… ? ») ou recopient le texte réglementaire.

**Ce que fait une IA**
- Titres à émojis (« 🚀 Fonctionnalités clés »), badges en série, paragraphe d'introduction promotionnel (« une solution puissante et intuitive pour… »), section « Contribuer » générique, conclusion « Bon codage ! ».

**À viser :** une phrase de description, installation, un exemple qui tourne avec son résultat, les limites connues, la source des données. Le README le plus court qui permet de s'en servir.

**Avant :**
> # 🚀 DateKit
> DateKit est une bibliothèque puissante et intuitive qui révolutionne la gestion des dates en Python. Grâce à son API élégante, elle vous permet de manipuler facilement vos dates.
> ## ✨ Fonctionnalités clés
> - **Simplicité :** une API facile à prendre en main

**Après :**
> # DateKit
> Calcule les jours ouvrés entre deux dates, jours fériés français compris.
> ```python
> from datekit import jours_ouvres
> jours_ouvres("2020-05-01", "2020-05-31")  # -> 18
> ```
> Ne gère pas encore les jours fériés locaux d'Alsace-Moselle.

(Projet fictif.)

---

## 20. Article tech sur l'IA (actualité, et article technique de praticien)

**Corpus :** Blog du Modérateur, article sur GPT-3 et un blog écrit par IA, 20 août 2020 ; éditorial de Centre Inffo « Qui a peur de l'intelligence artificielle ? », 18 novembre 2020 ; article critique de LADN sur GPT-3, 1er mars 2021.

**Observé chez les humains**
- Chapeau de deux phrases : le fait, puis la suite attendue.
- Chiffres concrets et datés : lancement le 11 juillet 2020, une dizaine d'articles publiés, plus de 26 000 visiteurs en deux semaines, 175 milliards de paramètres comparés aux 1,5 milliard de GPT-2.
- Sources nommées et liées (MIT Technology Review, billet d'origine, blog d'OpenAI), citations de personnes identifiées.
- Intertitres en questions, enthousiasme tempéré par des réserves précises (biais, « putaclic », détournements) ; pas de conclusion formelle, fin sur la prochaine étape.
- Côté éditorial : ironie et autodérision (l'auteur se demande si son texte sera le dernier écrit par un humain), questions courtes (« Trop racoleur ? »), titres-jeux de mots.

**Ce que fait une IA**
- « L'intelligence artificielle révolutionne notre quotidien et ouvre des perspectives fascinantes, tout en soulevant des questions éthiques cruciales. »
- Aucun chiffre daté, aucune source, conclusion équilibrée générique.

**À viser :** le fait daté, le chiffre comparé, la source nommée, une réserve précise plutôt qu'un « enjeux éthiques » général.

**Avant :**
> L'intelligence artificielle révolutionne notre quotidien et ouvre des perspectives fascinantes. Toutefois, elle soulève également des questions éthiques cruciales qu'il convient d'aborder avec prudence.

**Après :**
> Le modèle a rédigé 40 fiches produits en une heure pour un site de jardinage ; l'équipe en a gardé 12 après relecture. Les 28 autres inventaient des dimensions ou mélangeaient deux plantes.

(Exemple fictif.)

**Côté technique : article de praticien**

**Corpus :** guide sur la classification d'images par réseaux de neurones convolutifs, blog d'un cabinet de conseil informatique, par deux auteurs du cabinet, 25 octobre 2016 (archivé en 2019).

**Observé chez les humains**
- Un cas précis porte tout l'article : une compétition Kaggle où il faut reconnaître des conducteurs distraits, avec ses dix catégories et ses 22 500 images.
- Chaque affirmation de performance a son chiffre et sa mesure : 98 % de bonnes réponses par extraction de caractéristiques, 99 % après réentraînement, logloss de 0,37. La mesure est définie dans une note sous le paragraphe.
- Le terme anglais du métier reste, avec un équivalent français à la première apparition ou entre parenthèses (« noyaux de convolution », « caractéristiques (features) »). Les outils ont un nom : Keras, VGG-16, XGBoost.
- Les auteurs disent ce qu'ils ont choisi et pourquoi (« un excellent choix par défaut »), puis où ça coince : mémoire saturée par des lots trop gros, conducteurs prudents qui regardent à droite, confondus avec ceux qui discutent.
- Le « nous » désigne l'équipe qui a fait les essais, le « vous » le lecteur qui va les refaire. Un peu d'humour (Pikachu au volant) au début et à la fin, aucun dans les explications.
- Phrases de 18 mots en moyenne, de longueurs très inégales ; coquilles et anglicismes laissés ; références commentées en une phrase, annexe pour l'expérience de côté.

**Ce que fait une IA**
- Définition générale, liste d'avantages et d'inconvénients symétriques, « il existe plusieurs approches », aucun jeu de données, aucun échec, aucun choix assumé.

**À viser :** un problème, un jeu de données, une mesure, ce qui a marché, ce qui a raté. Expliquer un mécanisme par ce qui entre et ce qui sort. Dire quand la méthode ne vaut pas le coup.

**Avant :**
> Le fine-tuning est une technique puissante qui permet d'adapter un modèle pré-entraîné à une tâche spécifique. Il offre de nombreux avantages, notamment un gain de temps considérable et des performances accrues.

**Après :**
> Nous avons réentraîné les deux dernières couches sur 1 800 tickets de support étiquetés à la main. La précision passe de 81 à 88 %, mesurée sur 300 tickets mis de côté. Les erreurs qui restent viennent presque toutes des tickets qui parlent à la fois de facture et de livraison : nos étiqueteurs n'étaient pas d'accord non plus. En dessous de 500 exemples, le réentraînement faisait moins bien que le modèle d'origine.

(Exemple fictif.)

---

## 21. Documentation technique

**Corpus :** page « ssh » du wiki de documentation ubuntu-fr, dernière modification le 8 novembre 2018 (version archivée de janvier 2019).

**Observé chez les humains**
- Une phrase d'objet (« Cette page présente les usages les plus courants de SSH »), puis renvoi vers une page avancée.
- Impératif et vouvoiement (« Saisissez dans un terminal la commande suivante »), la commande, puis ce qu'elle renvoie (« qui retourne une ligne du type : »).
- Exemples réalistes avec de faux noms d'utilisateur et des adresses concrètes, notes « N.B. », avertissements appuyés, parfois en capitales (« n'oubliez JAMAIS »).
- Humour ponctuel (le programme xeyes : « l'œil de Moscou vous regarde depuis votre écran local ! »), aveu de difficulté (« En résumé (car les paragraphes ci-dessous… peuvent sembler confus à certains) »).
- Texte collaboratif donc inégal : sections très détaillées à côté d'autres sommaires, quelques fautes d'accord, un tableau des directives de configuration avec valeur par défaut et effet.
- Notes de bas de page, renvois vers forums et sites externes, pas de conclusion.

**Ce que fait une IA**
- « Dans ce guide complet, nous allons explorer pas à pas… », étapes numérotées toutes de même taille, « Félicitations ! Vous avez configuré… ».
- Explique ce qu'est un terminal à un lecteur qui configure un serveur, omet le résultat attendu de la commande et les pièges réels.

**À viser :** objet en une phrase, commande, résultat attendu, piège connu, renvoi. Le ton peut rester humain (une remarque, un avertissement franc).

**Avant :**
> Dans ce guide complet, nous allons explorer étape par étape comment configurer facilement votre serveur. Suivez attentivement ces instructions pour une installation réussie !

**Après :**
> Installez le paquet `nginx`, puis vérifiez qu'il tourne :
> `systemctl status nginx` doit afficher « active (running) ». Si le port 80 est déjà pris (Apache installé par défaut sur certaines images), nginx refuse de démarrer : arrêtez Apache d'abord.

---

## 22. Presse hi-fi (banc d'essai)

**Corpus :** banc d'essai d'un amplificateur intégré, signé Lionel Schmitt, 21 novembre 2016 (PDF mis en ligne par un revendeur).

**Observé chez les humains**
- Fiche technique détaillée : puissance par canal sous 8 et 4 ohms, taux de distorsion, rapport signal sur bruit, transformateur torique et sa puissance en VA, marque des transistors et des condensateurs, nombre de cartes.
- Écoute organisée par paramètre (grave, médium, aigu, scène sonore, étagement des plans, timbres, dynamique) ou par disque précis.
- Vocabulaire du métier et images sensorielles (timbres fruités, veloutés), métaphores (un « pur-sang » de la marque).
- Première personne assumée, aveu de préférence (l'auteur a possédé un modèle antérieur), exclamations courtes au milieu de longues phrases.
- Défauts relevés concrètement (pas de sortie ligne fixe, connectique perfectible), prix donné, verdict franc.

**Ce que fait une IA**
- « Un son riche, détaillé et équilibré qui ravira les audiophiles les plus exigeants », sans un disque cité ni une mesure.
- Aucun défaut, ou un défaut de principe (« le prix peut sembler élevé »).

**À viser :** mesures et composants nommés, écoute rattachée à un disque ou à un passage précis, un avis personnel daté par l'expérience de l'auteur, un vrai défaut, le prix.

**Avant :**
> Cet amplificateur offre un son riche, détaillé et parfaitement équilibré qui ravira les mélomanes les plus exigeants. Sa scène sonore impressionnante et ses basses profondes en font un choix incontournable.

**Après :**
> Sur l'ouverture du quatrième mouvement, les contrebasses restent lisibles même au-delà de la mi-course du volume, là où mon ancien intégré commençait à confondre les pupitres. L'aigu est plus réservé : les cymbales manquent un peu d'air. À 1 500 €, la sortie casque aurait mérité mieux qu'un simple réseau de résistances.

(Avis fictif.)

---

## 23. Forum d'entraide grand public

**Corpus :** forum HardWare.fr, sujet « Demande conseil achat », 11 juin 2012, en complément des fils Futura-Sciences (profil 2) et CommentÇaMarche (profil 6).

**Observé chez les humains**
- Le demandeur écrit un long message décousu (budget, usage, hésitations), avec des fautes courantes (« j'aimerai », « apparement ») et un ton familier.
- Les réponses sont courtes : une question pour préciser, un lien vers le guide d'achat du forum, un avis tranché.
- Ironie ou sarcasme envers les demandes vagues, smileys en code texte, abréviations (sav, pc).
- Prix en euros arrondis, produits désignés de façon vague par le demandeur et précise par ceux qui répondent.
- Le fil se termine souvent sans conclusion, ou par un « merci » du demandeur.

**Ce que fait une IA**
- Répond comme un service client : « Excellente question ! Voici quelques conseils pour vous aider à faire le meilleur choix », liste à puces exhaustive, « N'hésitez pas si vous avez d'autres questions ».

**À viser :** réponse courte, une question si la demande est floue, un conseil précis avec un prix ou une référence, un renvoi si un guide existe. Tutoiement si le forum tutoie.

**Avant :**
> Excellente question ! Le choix d'un ordinateur dépend de nombreux facteurs. Voici quelques conseils pour vous aider à faire le meilleur choix en fonction de vos besoins et de votre budget.

**Après :**
> Tu fais quoi avec ? Si c'est bureautique et films, n'importe quel portable à 500 € avec un SSD fera l'affaire. Si tu joues, regarde le topic config du forum avant d'acheter, la carte graphique change tout.

---

# Consommation, technique pro, commerce et candidature

Huit profils de plus. Trois d'entre eux (remerciement d'entretien, proposition commerciale, négociation entre entreprises) n'ont pas encore de corpus humain daté d'avant 2020 : ils sont marqués **corpus à compléter** et s'appuient sur les conventions du genre. La meilleure façon de les renforcer est d'ajouter vos propres textes avec `scripts/ajouter.py` (voir `SKILL.md`).

---

## 24. Réclamation de consommateur (forum)

**Corpus :** forum Que Choisir, fil « Rue du commerce versus la poste colis livré ? », 21 juin au 4 juillet 2013, avec réponses de l'enseigne.

**Observé chez les humains**
- Chronologie précise : montant (450 euros), dates au format court (10/06, 11/06), mode d'envoi, numéro de service client, délai du médiateur (deux mois).
- Émotion exprimée franchement : ponctuation multiple (« ???? », « !!!! »), points de suspension, images familières (être assise entre deux chaises, la partie de ping-pong qui commence), menace de mauvaise publicité.
- Question finale concrète (« Quel recours si la réponse du médiateur est négative ? ») et aveu d'impuissance, signature au prénom et « Cordialement ».
- Clôture du fil par le consommateur : issue obtenue, remerciement nominatif à la personne du service client, conseil aux autres lecteurs, « Cdlt ».

**Ce que fait une IA**
- Écrit une réclamation impeccable et impersonnelle (« Je me permets de vous contacter concernant un problème rencontré lors de ma commande »), sans date, sans montant, sans colère.
- Ou l'inverse : une indignation générique sans faits.

**À viser :** la chronologie datée et chiffrée, l'émotion de l'auteur dans ses mots, la question précise. Pour une lettre envoyée à l'entreprise (et non un post de forum), passer au profil 5 (courrier formel) en gardant les faits.

**Avant :**
> Je souhaite vous faire part de mon profond mécontentement concernant ma récente commande. En effet, plusieurs dysfonctionnements ont considérablement impacté mon expérience client. J'espère sincèrement qu'une solution rapide et satisfaisante pourra être trouvée.

**Après :**
> Commande du 3 mars, aspirateur à 189 €. Livré le 12 avec le tube cassé. J'ai ouvert un ticket le jour même (n° 48213), relancé le 19 et le 26 : toujours rien. On me demande maintenant de renvoyer l'appareil à mes frais ??? Quelqu'un a déjà obtenu un remboursement chez eux sans passer par le médiateur ?

(Faits fictifs.)

---

## 25. Documentation technique de fabricant

**Corpus :** guide Legrand « Norme NF C 15-100 », référence MM 216017, décembre 2016 (amendement 5 et arrêtés du 3 août 2016).

**Observé chez les humains**
- Adressé aux électriciens par « vous », phrases courtes et intertitres nominaux (« Plus de prises par circuit »).
- Règles au présent avec « doit », « doivent », « interdit » ; consignes à l'infinitif (« Prévoir 1 disjoncteur par… »).
- Valeurs et références sans commentaire : articles de la norme par leur numéro (7-701, 7-711), sections en mm², calibres en A, différentiels 30 mA de type A, AC, F ou Hpi, puissances en kW.
- Tableaux au centre du document : type de circuit, section minimale, calibre maximal, nombre de points ; volumes de salle de bains avec codes IP et « interdit / autorisé ».
- Encadrés « Remarque », « À noter », « Rappel », notes numérotées, sigles du métier non développés (DCL, GTL, ETEL, AGCP, TBTS).
- Blocs commerciaux séparés et identifiés (« Les solutions Legrand ») : la règle et la promotion ne se mélangent pas.

**Ce que fait une IA**
- Explique ce qu'est un disjoncteur à un électricien, développe chaque sigle, enrobe la règle de bénéfices (« pour une installation sûre et performante »).
- Donne des valeurs sans renvoi à l'article de la norme, ou invente un numéro d'article.

**À viser :** règle, valeur, article, exception, dans cet ordre ; un tableau dès qu'il y a plus de trois valeurs ; le commercial à part. Ne jamais compléter une valeur normative de mémoire : la reprendre de la source.

**Avant :**
> Pour garantir une sécurité optimale, il est essentiel de bien dimensionner les circuits de votre installation. Le choix de la section des câbles joue en effet un rôle crucial dans la protection des personnes et des biens.

**Après :**
> Circuit prises 16 A : 2,5 mm² cuivre, 12 socles au plus. Circuit dédié plaque de cuisson : 6 mm², disjoncteur 32 A. Rappel : chaque circuit est protégé par un différentiel 30 mA (voir tableau 2 pour le type).

(Valeurs à vérifier dans la norme en vigueur ; ne pas les reprendre sans contrôle.)

---

## 26. Article technique pour professionnels (normes)

**Corpus :** brochure Promotelec sur l'amendement 5 de la NF C 15-100, applicable aux logements neufs à partir du 27 novembre 2015 (information professionnelle, le texte normatif étant celui d'AFNOR).

**Observé chez les humains**
- Structure fixe par sujet : intertitre, liste de la nouvelle règle, puis encadré « Explication » d'une ou deux phrases sur le but (sécurité, continuité de service, simplicité).
- Sigles développés une fois puis abrégés (DDR, DCL, ECS, LES, IRVE, AGCP), citations précises : norme, amendement, partie (7-771), articles réglementaires (R. 111-18 à R. 111-18-7), dates des décrets.
- Typographie française rigoureuse des nombres : virgule décimale (2,5 mm²), espace avant l'unité (600 mm, 0,60 m), milliers séparés (500 000 Ω), symboles ≤ et ≥.
- Ton neutre et rassurant, avertissement final rappelant que seul le texte de la norme fait foi.

**Ce que fait une IA**
- Résume la norme en généralités (« la nouvelle réglementation renforce la sécurité des installations »), sans numéro de partie ni date d'application.
- Mélange les versions de la norme ou invente un amendement.

**À viser :** ce qui change, à partir de quand, pour quels ouvrages, pourquoi ; la référence exacte ; la mention de la source qui fait foi. Si la référence manque dans le texte d'origine, le signaler au lieu de la compléter.

**Avant :**
> La norme électrique évolue régulièrement afin de toujours mieux protéger les occupants. Les professionnels doivent donc rester attentifs aux dernières exigences pour garantir des installations conformes et performantes.

**Après :**
> Depuis l'amendement applicable aux permis déposés à partir du 1er janvier, les circuits d'éclairage des pièces d'eau passent sous un différentiel de type A. Explication : les drivers LED génèrent des courants de défaut à composante continue que le type AC détecte mal. Seul le texte AFNOR fait foi.

(Exemple fictif : dates et règles à reprendre de la norme réelle.)

---

## 27. Négociation tarifaire

**Corpus (côté client) :** Forumconstruire, fils sur la négociation de devis d'artisans (24 au 27 août 2019) et sur les remises artisan non répercutées (26 et 27 avril 2007). **Côté entreprise : corpus à compléter.**

**Observé chez les humains**
- On négocie avant la signature, rarement en cours de chantier ; par téléphone ou en face à face plutôt que par écrit.
- Arguments concrets : comparaison de trois devis par lot, prix au m², écart entre prix public et prix artisan (remise de 30 % sur un carrelage à 21 €/m², par exemple), séparation fourniture et pose.
- Demander d'expliquer l'écart plutôt que bluffer sur un concurrent moins cher, que les artisans repèrent vite. Méfiance envers une remise trop forte (au-delà de 10 %, signe d'un prix de départ gonflé).
- Ton direct, abréviations du métier (MO, MOE, F et P), humour sur le marchandage.

**Conventions du genre côté entreprise (sans corpus daté)**
- Une demande ou une concession par message, chiffrée (prix unitaire, volume, délai de paiement), avec sa contrepartie (« si vous engagez 500 unités sur l'année, nous passons à 11,40 € »).
- Justification factuelle d'une hausse (coût d'une matière, indice, date d'effet), date de validité de l'offre.
- Aucun superlatif sur la relation (« partenariat privilégié »), aucune menace implicite.

**Ce que fait une IA**
- « Nous apprécions grandement notre collaboration et souhaiterions explorer ensemble des pistes d'optimisation tarifaire mutuellement bénéfiques. » Aucun chiffre, aucune contrepartie.

**À viser :** le chiffre demandé ou concédé, la raison, la contrepartie, la date limite.

**Avant :**
> Nous apprécions grandement notre collaboration et souhaiterions explorer ensemble des pistes d'optimisation tarifaire mutuellement bénéfiques afin de pérenniser notre partenariat.

**Après :**
> Votre devis du 12 mars est à 14,20 € l'unité. Pour 2 000 pièces livrées en deux fois, nous visons 12,80 €. Si c'est possible, je signe avant le 31 et nous réglons à 30 jours au lieu de 45.

(Chiffres fictifs.)

---

## 28. Proposition commerciale (corpus à compléter)

**Conventions du genre (sans corpus daté) :** reformulation du besoin du client dans ses termes, solution proposée, livrables, calendrier en dates, prix détaillé par poste, conditions (validité, paiement), références comparables, interlocuteur nommé. Un mémoire technique de marché public suit en plus le cadre imposé par l'acheteur, sans copier-coller d'une offre à l'autre.

**Ce que fait une IA**
- « Forts de notre expertise reconnue et de notre approche innovante, nous vous proposons un accompagnement sur mesure pour relever vos défis. » Aucune reprise du besoin réel, prix global sans détail, calendrier en « phases ».

**À viser :** la première page reprend le problème du client avec ses chiffres ; chaque livrable a une date et un prix ; une référence comparable nommée. Pour enrichir ce profil, ajouter de vraies propositions (anonymisées) avec `ajouter.py texte-modèle --registre "proposition commerciale"`.

**Avant :**
> Forts de notre expertise reconnue et de notre approche résolument innovante, nous vous proposons un accompagnement sur mesure pour relever ensemble vos défis digitaux.

**Après :**
> Vous perdez environ 30 % des visites mobiles sur la page panier (votre brief du 4 mars). Nous proposons un audit de cette page en 10 jours ouvrés (3 200 € HT), puis la refonte du parcours en 6 semaines (14 500 € HT). Livraison de l'audit au plus tard le 28 mars.

(Chiffres fictifs.)

---

## 29. Mail de remerciement après entretien (corpus à compléter)

**Conventions du genre (sans corpus daté) :** court (quatre à six lignes), envoyé le lendemain, il remercie, reprend un point précis de l'échange (une mission, un projet, une question posée), relie ce point à une expérience du candidat, confirme l'intérêt, sans relance insistante. Formule de fin sobre.

**Ce que fait une IA**
- Trop long, trop enthousiaste (« Je tenais à vous exprimer ma profonde gratitude pour cet échange passionnant et enrichissant »), aucun élément propre à l'entretien, triades de qualités.

**À viser :** un détail que seul ce candidat pouvait mentionner, une phrase sur le lien avec son parcours, rien de plus. Pour enrichir ce profil, ajouter vos propres mails avec `ajouter.py mail-envoyé --registre "remerciement entretien"`.

**Avant :**
> Je tenais à vous exprimer ma profonde gratitude pour cet échange passionnant et enrichissant. Notre discussion a renforcé ma motivation et ma conviction que je pourrais apporter une réelle valeur ajoutée à votre équipe dynamique.

**Après :**
> Bonjour Madame Laurent,
> Merci pour l'entretien d'hier. Le projet de migration du catalogue dont vous m'avez parlé ressemble beaucoup à celui que j'ai mené l'an dernier sur 40 000 références ; je serais heureux d'y contribuer.
> Bien cordialement,

(Exemple fictif.)

---

## 30. CV junior

**Corpus :** dossier « Exemples de CV » de l'ANPE, 2003, 27 CV dont plusieurs de débutants (comptable débutant, chargée de communication de 22 ans, agents d'accueil et administratifs nés en 1982).

**Observé chez les humains**
- Formation en premier, puis stages et emplois d'été ou à temps partiel avec leur durée (« stage de 2 mois »).
- Lignes sans verbe ou à l'infinitif (« Accueil téléphonique », « Saisir les commandes »), listes de logiciels et de langues, centres d'intérêt en fin de CV.
- Formats de date hétérogènes (2000/2003, 07/2001), données personnelles fréquentes à l'époque (âge, permis), qu'on retire aujourd'hui.

**Ce que fait une IA**
- Accroche gonflée (« Jeune diplômé dynamique et passionné, doté d'excellentes capacités d'adaptation »), qualités sans preuve, verbes d'action en série identiques (« Piloté », « Optimisé ») pour un stage de deux mois.

**À viser :** formation et diplôme datés, chaque stage avec une tâche concrète et si possible un chiffre (nombre d'appels, de dossiers, d'élèves), compétences vérifiables. Pas d'adjectif sur soi.

**Avant :**
> Jeune diplômée dynamique et rigoureuse, passionnée par la communication digitale, je souhaite mettre mes compétences au service d'une entreprise innovante.
> Stage chez Agence Lumen : Gestion et optimisation des réseaux sociaux.

**Après :**
> Licence pro communication, IUT de Tours (2019).
> Stage, Agence Lumen (avril à juin 2019) : rédaction de 3 publications par semaine pour deux clients, suivi mensuel des statistiques sur tableur.

(Profil fictif.)

---

## 31. CV senior

**Corpus :** même dossier ANPE 2003 : comptables, responsable marketing, directeur commercial, chef de projet multimédia, secrétaire de direction, avec des carrières de 1966 à 2003.

**Observé chez les humains**
- Expériences longues, parfois regroupées par domaine de compétence (CV fonctionnel) plutôt que par date.
- Résultats chiffrés là où ils existent (progression du chiffre d'affaires, taille d'équipe, volumes traités, montants d'investissement), souvent en double devise au moment du passage à l'euro.
- Phrases à la première personne chez certains, lignes sans verbe chez d'autres, abréviations du métier ; la longueur de carrière est assumée (« 17 ans d'expérience »).
- Conseil de rédaction constant pour les cadres : contexte de chaque poste (secteur, équipe, budget), réalisations mesurables, pas d'ancien détail inutile.

**Ce que fait une IA**
- « Leader visionnaire doté d'une solide expérience de plus de 20 ans, reconnu pour ma capacité à fédérer les équipes et à piloter la transformation. » Réalisations vagues (« Amélioration significative des performances »).

**À viser :** pour chaque poste, contexte chiffré (équipe, budget, périmètre) et deux ou trois résultats mesurables ; les débuts de carrière résumés en une ligne ; une accroche de deux lignes au plus, factuelle.

**Avant :**
> Leader visionnaire doté de plus de 20 ans d'expérience, reconnu pour ma capacité à fédérer les équipes et à piloter avec succès des transformations d'envergure.
> Directeur commercial : amélioration significative des performances commerciales.

**Après :**
> Directeur commercial, Fabrinox (2012 à 2019) : équipe de 14 commerciaux, 38 M€ de chiffre d'affaires. Ouverture de l'Allemagne et de la Belgique (+6 M€ en trois ans), réduction du délai moyen de devis de 9 à 4 jours.
> De 1995 à 2012 : vente et gestion de comptes dans l'industrie (détail sur demande).

(Profil fictif.)

---

# Prises de parole de cadres et de techniciens en ligne

---

## 32. Article LinkedIn de cadre (RH, finance, marketing)

**Corpus :** articles LinkedIn Pulse en français : « Les « nouveaux » défis des D.R.H », par un DRH Groupe (18 juillet 2017) ; « Évaluer la performance de la fonction Finance… », par un consultant en direction financière (13 décembre 2015) ; « La mort du directeur marketing « à la papa » », par un dirigeant marketing (22 octobre 2015).

**Observé chez les humains**
- Le jargon d'entreprise y est authentique et abondant : « écosystème », « donner du sens », « valeur ajoutée », « Business Partner », « agilité », « data-driven », sigles du métier (SIRH, GPEC, KPI, ROI, DMP, RTB, SEM). On ne le chasse donc pas systématiquement dans ce genre.
- Ce qui le rend humain : des sources datées et nommées (une étude Qlik-CGI-EBG du 13/06/2017, Gartner 2012, McKinsey et EY en lien, une DRH primée nommée), des notes numérotées en fin d'article, des exemples tirés de l'expérience de l'auteur (« J'ai utilisé ce référentiel pour évaluer la performance de la DAF d'une société internationale industrielle cotée »).
- Titres et accroches à l'humour daté (« ces 5 menaces qui empêchent les responsables marketing de dormir la nuit, et qui ne disparaîtront pas après Halloween »), intertitres en questions (« Union entre égaux ou OPA hostile ? »).
- Longs paragraphes, énumérations en tirets avec étiquette, points de suspension, parenthèses ironiques (« (cf plus haut si vous êtes perdu) »).
- Fautes et coquilles laissées (« passé » pour passer, « de de », « Excell »), anglicismes non traduits (challenger, white papers), tirets d'incise collés.
- Fin sur une question au lecteur (« Et vous ! Vous sentez-vous nouveau ou ancien DRH ? »), une citation célèbre ou un lien vers l'offre de l'auteur.

**Ce que fait une IA**
- Paragraphes d'une phrase empilés, émoji en tête de ligne, accroche « Je suis ravi(e) de partager… », triade de leçons, aucune source datée, aucune expérience vécue, conclusion « Qu'en pensez-vous ? 👇 ».

**À viser :** garder le vocabulaire du métier de l'auteur, mais ancrer chaque idée dans un fait daté, une source nommée ou une expérience propre ; paragraphes de vraie longueur ; une seule question au lecteur à la fin, s'il en faut une.

**Avant :**
> 🚀 Le rôle du DAF évolue !
>
> Aujourd'hui, il n'est plus seulement un gardien des chiffres.
>
> C'est un véritable business partner. 💡
>
> Qu'en pensez-vous ? 👇

**Après :**
> En 2019, mon équipe a passé 11 jours par mois sur la clôture. Nous sommes descendus à 6 en supprimant deux rapprochements manuels que plus personne ne lisait (et en arrêtant de refaire en Excel ce que l'ERP sortait déjà). Le temps gagné est allé aux prévisions de trésorerie que le comité de direction réclamait depuis deux ans. Vous avez fait le même exercice ? Je suis preneur de vos chiffres.

(Exemple fictif.)

---

## 33. Billet de développeur ou de CTO

**Corpus :** billet Medium « La dette technique : une supercherie mythologique pour galériens de l'IT », par le dirigeant d'un hébergeur cloud français, 26 septembre 2019.

**Observé chez les humains**
- Ouverture en scène de fiction burlesque (un développeur flagellé en comité de direction pour obtenir trois jours-homme), puis thèse provocatrice en une ligne (« la dette technique n'existe pas »).
- Argot et familiarité assumés (daube, merdouille, se barrer, bazillions), mêlés à du vocabulaire financier précis (amortissement, ligne d'investissement, ROI, décommissionnement).
- Exemples de la propre entreprise de l'auteur, chiffrés : un composant réécrit en deux jours après une première version de huit mois, 400 micro-services, du code de neuf ans encore en production, une base Riak abandonnée pour PostgreSQL.
- Métaphore filée sur tout le billet (la tente Quechua, l'Algeco, l'immeuble haussmannien), apartés entre parenthèses (« note pour moi-même »), passage du « vous » au « tu ».
- Mots anglais du métier sans traduction (churn, tooling, run, on premise), noms d'outils réels, note de bas de page vers une conférence, remerciements aux relecteurs, signature promotionnelle de l'entreprise.

**Ce que fait une IA**
- « La dette technique est un enjeu majeur pour les équipes de développement. Dans cet article, nous allons explorer ses causes, ses conséquences et les meilleures pratiques pour la gérer efficacement. » Liste de bonnes pratiques génériques, aucun exemple vécu.

**À viser :** une thèse tranchée, des exemples maison chiffrés (durées, nombres de services, versions), le vocabulaire réel de l'équipe, une métaphore tenue jusqu'au bout plutôt que trois images différentes. Le ton peut être drôle et familier si c'est la voix de l'auteur.

**Avant :**
> La dette technique représente un défi majeur pour les équipes de développement. Il est essentiel de l'identifier, de la mesurer et de la réduire progressivement afin de garantir la pérennité et la performance des applications.

**Après :**
> Notre premier moteur de recherche tenait en 300 lignes de Python écrites un week-end. Il a tenu deux ans. Quand il a commencé à mettre 4 secondes par requête, on ne l'a pas « remboursé » : on l'a jeté et remplacé par Elasticsearch en trois semaines. Ce week-end-là n'était pas une dette, c'était le meilleur investissement de la boîte.

(Exemple fictif.)

---

## 34. Article produit (Product Owner, CPO)

**Corpus :** article Medium « Is Product Owner the new AMOA? », publication d'un cabinet de conseil, 12 novembre 2018.

**Observé chez les humains**
- Titre en anglais, sous-titre en français, vocabulaire produit et agile en anglais (backlog, User Stories, MVP, Time to Market, ownership), sigles de la gestion de projet française (MOA, MOE, AMOA, COPIL, PV de recette, SFD).
- Opposition structurée entre deux rôles, illustrée par des entreprises nommées et une étude datée (rapport VersionOne 2018), un tableau comparatif.
- Expressions idiomatiques (« c'est là que le bât blesse », « dans le même bateau »), ironie (« après tout, le cahier des charges et le PV de recette sont là pour ça ! »), néologisme (« ScrumFall »).
- On y trouve « Soyons honnêtes cependant : », des tirets d'incise et une fin « Et vous, quelles sont vos idées ? N'hésitez pas à réagir en commentaires ! » : des motifs du catalogue, ici humains, parce qu'ils sont isolés et qu'ils précèdent un argument chiffré (un PO tient deux produits, un AMOA quatre ou cinq projets par an).
- Coquilles (« un points clé », « venants »), mention du coauteur.

**Ce que fait une IA**
- « Dans un monde en constante évolution, le rôle du Product Owner est plus crucial que jamais. » Définitions de manuel sans comparaison chiffrée ni exemple d'entreprise.

**À viser :** une distinction précise entre deux pratiques, des ordres de grandeur concrets (produits par PO, durée de sprint, taille d'équipe), un exemple d'organisation réelle ou vécue, le vocabulaire mixte que l'équipe utilise vraiment.

**Avant :**
> Dans un monde en constante évolution, le Product Owner joue un rôle plus crucial que jamais. Véritable chef d'orchestre, il assure l'alignement entre les besoins métiers et les équipes techniques.

**Après :**
> Chez nous, un PO tient un seul produit et assiste à tous les dailies. Quand on lui en a confié un deuxième, les sprints sont passés de 80 % à 55 % de stories livrées en un trimestre : il n'avait plus le temps de répondre aux questions des développeurs dans la journée.

(Exemple fictif.)

---

# Critique culturelle et forums de fans

---

## 35. Critique musicale (presse)

**Corpus :** critique d'album sur Purecharts (chartsinfrance.net), 16 décembre 2016 ; brèves de concerts de Télérama, 6 avril 2016.

**Observé chez les humains**
- Attaque par le contexte de l'artiste (sa réputation, l'actualité qui a pesé sur le disque) plutôt que par le son.
- Vocabulaire des genres et des instruments (pop, soul, space rock, boîte à rythmes, bandonéon, voix rauque, timbre nasal), comparaisons avec d'autres artistes nommés, avant et après dans la carrière.
- Images brèves et datées (« Un délicieux bain de nostalgie »), métaphores tirées de l'univers du disque, ironie affectueuse (« blanc-bec hippie »).
- Verdict en prose, sans note dans ces exemples ; dans les brèves, une exclamation suffit (« Immanquable ! », « Réjouissant »).
- Les paroles sont décrites par leurs thèmes plutôt que citées longuement.

**Ce que fait une IA**
- « Un album riche et profond, porté par des mélodies envoûtantes et des textes poignants, qui confirme le talent unique de l'artiste. » Aucun titre de morceau, aucun instrument, aucune comparaison.

**À viser :** un morceau ou un moment précis nommé, un instrument ou un choix de production, une comparaison avec un disque antérieur ou un autre artiste, un avis tranché. Ne pas recopier de paroles.

**Avant :**
> Avec cet album riche et profond, l'artiste nous offre des mélodies envoûtantes et des textes poignants qui confirment son talent unique et sa sensibilité à fleur de peau.

**Après :**
> Fini les guitares saturées du disque précédent : un piano, une contrebasse, et la voix poussée si près du micro qu'on entend la respiration. Le troisième titre, presque parlé, est le plus beau du disque ; la reprise de clôture, en revanche, n'ajoute rien.

(Exemple fictif.)

---

## 36. Critique de cinéma (presse)

**Corpus :** critique de La Momie sur Écran Large (juin 2017, version archivée en 2019) ; critique du Jour d'après de Hong Sangsoo dans Les Inrockuptibles (juin 2017).

**Observé chez les humains**
- Deux pôles très marqués.
  - **Écran Large** : titre-calembour (« la critique qui embaume »), intertitres pastiches en anglais ou en latin, légendes photo moqueuses, comparaisons pop culture (jeu vidéo, dessin animé), insolence assumée envers les acteurs, verdict négatif argumenté sur le montage et la post-production.
  - **Les Inrockuptibles** : première phrase très longue qui situe le film dans l'œuvre du cinéaste avec la liste de ses trois films précédents entre parenthèses, vocabulaire cinéphile (marivaudage, grammaire, plan), contexte biographique du réalisateur, jeux de mots érudits (un pays du Matin pas si calme, un adultère au cube), émotion à la première personne du pluriel, exclamation, fiche finale (pays, année, durée).
- Dans les deux cas : un avis net, des scènes ou des personnages précis, des noms d'acteurs et de films de référence.

**Ce que fait une IA**
- « Un film visuellement saisissant porté par des performances remarquables, qui interroge avec subtilité les thèmes de l'amour et de la trahison. » Ni scène, ni plan, ni référence, ni position.

**À viser :** choisir son pôle (insolent ou cinéphile) selon le support, nommer une scène, un plan, un acteur, un film de comparaison, et trancher.

**Avant :**
> Visuellement saisissant et porté par des performances remarquables, ce film interroge avec subtilité les thèmes universels de l'amour et de la trahison, offrant une expérience cinématographique inoubliable.

**Après :**
> Tout le film tient dans le plan du dîner, filmé d'un bloc : vingt minutes de verres qu'on remplit et de reproches qu'on retient, jusqu'à ce que le zoom (le seul du film) vienne chercher le visage de l'actrice au moment où elle comprend. Le reste est plus convenu.

(Exemple fictif.)

---

## 37. Forum de fans (musique, cinéma)

**Corpus :** forum HardWare.fr, sujet sur un nouvel album de Daft Punk, 28 février 2005 ; forum DVDClassik, sujet « Vos 20 meilleurs films depuis 2000 ? », membres inscrits entre 2003 et 2005.

**Observé chez les humains**
- Messages très courts, souvent une ligne, écriture phonétique et abréviations (« c », « ke », « enkore »), accents oubliés, grossièretés, smileys du forum en code.
- Jugements brutaux et comparaison immédiate avec le disque précédent (« encore pire que le deuxième ? »), private jokes, autodérision.
- Chez les cinéphiles : listes numérotées avec le réalisateur après chaque titre, règles du jeu discutées (un film par réalisateur, date de sortie française ou de production), avis d'un mot (« très beau », « déçu »), ironie, abréviations (réal', vol1).

**Ce que fait une IA**
- Rédige un avis de fan comme une critique de presse, avec structure en trois paragraphes et vocabulaire choisi, ou imite le langage SMS de façon caricaturale.

**À viser :** quand on réécrit un message de forum, rester bref, garder les abréviations et le ton de l'auteur, une comparaison avec l'œuvre précédente, une liste si le sujet en demande une. On n'ajoute pas de fautes que l'auteur ne fait pas.

**Avant :**
> Je dois avouer que ce nouvel opus m'a profondément déçu. Si certains morceaux conservent l'énergie caractéristique du groupe, l'ensemble manque cruellement de cohérence et d'inspiration.

**Après :**
> Écouté deux fois. Trois bons titres, le reste c'est le précédent en moins bien. Le single passe encore, mais la fin de l'album, sérieux… :/

---

# Direction informatique, gestion de projet et feuille de route

---

## 38. Billet de DSI

**Corpus :** deux billets de la rubrique « DSI Experience » d'IT-Connect, écrits par le DSI d'une ETI de 400 personnes : « Tous les lundis matin » (3 mars 2015) et « DSI Experience : j'embauche ! » (24 mars 2015).

**Observé chez les humains**
- L'auteur se situe d'emblée et chiffre son périmètre : ETI de 400 personnes, activité internationale 24/7, région parisienne, zone industrielle. Le « je » du DSI alterne avec le « nous » de son équipe.
- Le billet part d'un fait de la semaine (trois CV arrivés après des semaines de silence, les contrôles du lundi matin) et en tire une règle de conduite. Pas de tour d'horizon du métier.
- Listes d'actions concrètes à l'infinitif ou à l'impératif, avec le matériel réel : NTP, onduleurs, sondes d'hygrométrie, SAN en miroir, contrôleurs wifi, restauration d'une VM au hasard. Les détails vont jusqu'au sèche-cheveux pour tester une sonde et au 3699 pour l'heure exacte.
- Guillemets de distance sur les mots du métier (« métier », « jobs », « routines », « bon » candidat), sigles avec points (D.S.I, S.I, E.T.I), gras sur les phrases clés, points de suspension fréquents, « etc... » et espaces irréguliers.
- Ton direct et un peu taquin : énumération qui dérape (« liberté de manger à 11h pour les lève-tôt, à 12h comme les poules »), parenthèses d'aparté (« oui, allez-y ! »), post-scriptum qui désamorce, question finale au lecteur (« Alors, prêts à passer une bonne semaine ? »).
- Signature qui résume la personne en traits courts : « autodidacte », « Aime les choses "simples" », « Pragmatique ».

**Ce que fait une IA**
- « Dans un contexte de transformation numérique, le DSI doit relever de nombreux défis : sécurité, cloud, recrutement des talents. » Généralités sur le rôle du DSI, aucun équipement nommé, aucun chiffre sur l'entreprise, conclusion sur l'« alignement stratégique ».

**À viser :** la taille et le contexte de l'entreprise dès les premières lignes, un fait vécu daté (cette semaine, depuis quelques semaines), des actions qu'un administrateur pourrait reprendre telles quelles, les noms réels du matériel et des outils, une pointe d'humour personnel. Le DSI parle en responsable qui met les mains dans la salle serveurs, pas en consultant.

**Avant :**
> La supervision constitue un pilier essentiel de la gestion d'un système d'information. Cependant, elle ne saurait suffire à elle seule : il est crucial de mettre en place des procédures de contrôle régulières afin de garantir la continuité de service.

**Après :**
> Chez nous, la supervision remonte tout, sauf ce qu'on a oublié de lui faire surveiller. Alors le lundi à 9h, on restaure un fichier au hasard, on coupe un onduleur pour voir s'il crie et on vérifie que l'horloge du firewall n'a pas pris deux minutes d'avance. Une heure par semaine, et on dort mieux.

(Exemple fictif.)

---

## 39. Billet de chef de projet

**Corpus :** billet « Quel poste avant de devenir chef de projet ? » du blog anyideas.net, tenu par un chef de projet informatique, 6 octobre 2015 (archivé le 16 octobre 2015).

**Observé chez les humains**
- Le billet répond à un message de lecteur cité en entier, avec ses retours à la ligne d'origine. L'auteur répond en pair qui a vécu la situation, pas en formateur.
- Intertitres familiers ou détournés : « Tu vas répondre à la question ou pas ? », « Ce n'est pas la taille qui compte… » suivi de la référence à Coluche entre parenthèses.
- Une comparaison filée tirée de la vie courante (apprendre le vélo sur un parking vide le dimanche, puis rouler à 8h dans Paris le lundi), des expressions orales (« je vous le re-donne en mille », « et tout le toutim », « un paquebot sans pilote »).
- Vocabulaire du métier sans détour : livrables, engagements, cycles projet, intérim, réunion de spécifications, projets de 3-4 mois. La PNL est citée et expliquée en une phrase.
- Gras sur deux ou trois mots par paragraphe, émoticônes 🙂 et 😉, coquilles (« accummuler », « Cela répond-t-il »), points de suspension, question finale au lecteur.

**Ce que fait une IA**
- « Devenir chef de projet est un objectif ambitieux qui nécessite un ensemble de compétences variées : leadership, communication, organisation. Voici les étapes clés pour y parvenir. » Liste de qualités abstraites, aucune situation de projet, aucun ordre de grandeur.

**À viser :** partir d'un cas réel (une question reçue, un projet raté, une réunion qui a mal tourné), parler du terrain avec ses personnes, ses durées et ses budgets, donner un conseil qu'on peut appliquer lundi. Le ton peut être oral et l'humour personnel ; les conseils restent précis.

**Avant :**
> Pour réussir en tant que chef de projet, il est essentiel de développer des compétences en communication et en gestion des parties prenantes. Une bonne planification permet par ailleurs d'anticiper les risques et d'assurer le succès du projet.

**Après :**
> Mon premier forfait faisait 18 jours. On en a passé 70. Le client envoyait chaque matin une nouvelle version de son fichier Excel de « problèmes » et personne n'avait signé les spécifications. Si c'était à refaire, je ferais valider le périmètre avant la première ligne de code, et je suspendrais le projet au premier jalon raté.

(Exemple fictif.)

---

## 40. Construire une roadmap (billet de responsable produit)

**Corpus :** billet Medium « Comment nous construisons notre produit chez Luko » (série ProductStories, n° 1), par la responsable produit d'une start-up d'assurance de 20 personnes, 4 avril 2019 ; seule la date affichée par Medium l'atteste, la première archive date de 2021.

**Observé chez les humains**
- La roadmap est décrite par le rituel qui la produit, pas par une définition : réunion mensuelle de toute l'équipe, projets soumis la semaine précédente, une minute par projet « top chrono », une minute pour l'équipe technique, vote, ratio importance business sur complexité technique.
- Chiffres sur l'équipe (20 personnes, 60 % de technique), dates précises (« entre juin et août 2018 »), outil nommé (Notion), personnes nommées par leur prénom et leur rôle (« Benoit, notre CTO »).
- Étapes numérotées avec des émojis chiffres, parenthèses de ton parlé (« oui, vraiment toute, et pas uniquement le head of X ou la head of Y »), « et hop », smileys « :) ».
- Mots anglais du produit gardés tels quels (features, pitcher, head of, Customer Success), mélange avec le français courant.
- Le bénéfice cité est concret et personnel : « ça m'aide à dire non plus facilement si quelqu'un vient me voir avec une idée en plein milieu du mois ».

**Ce que fait une IA**
- « Une roadmap produit efficace repose sur trois piliers : une vision claire, une priorisation rigoureuse et une communication transparente. Voici les étapes clés pour construire la vôtre. » Étapes génériques (définir la vision, collecter les besoins, prioriser, partager), sans rythme, sans chiffre, sans exemple d'arbitrage.

**À viser :** raconter comment l'équipe fabrique réellement sa roadmap (qui propose, quand, combien de temps, qui tranche, avec quel critère), donner la taille de l'équipe et la fréquence, nommer l'outil, montrer un arbitrage ou un refus. Une roadmap décrite sans calendrier ni critère de choix sonne faux.

**Avant :**
> Élaborer une roadmap produit est un exercice stratégique qui permet d'aligner l'ensemble des parties prenantes autour d'une vision commune. Il convient de prioriser les initiatives en fonction de leur valeur et de leur faisabilité.

**Après :**
> Notre roadmap se décide le premier lundi du mois, en une heure. Chacun a rempli sa fiche la semaine d'avant : le problème, combien de clients il touche, la solution qu'il voit. Une minute de pitch, une minute pour que les développeurs donnent leur estimation, puis on vote. Ce qui n'est pas passé attend le mois suivant, y compris les idées du patron.

(Exemple fictif.)

---

## 41. Post LinkedIn

**Corpus :** huit posts publics en français, d'octobre 2018 à décembre 2019 : une recruteuse informatique, un post sur un outil de recrutement, un fondateur d'agence (deux posts), un dirigeant de PME, un spécialiste du droit du travail, un sondage sur la grève de décembre 2019, un salarié seul au bureau avant Noël. Pour un article long, voir le profil 32.

**Observé chez les humains**
- Le post part le plus souvent d'un fait récent et situé : « la semaine dernière », « hier », « ce matin », un lundi de grève. Pas d'accroche travaillée pour faire cliquer sur « voir plus ».
- La longueur va de 20 à 200 mots. Quatre posts sur huit tiennent en 40 mots ou moins. L'un raconte un premier cours donné à HEC, huit ans après des concours ratés, en une phrase, et s'arrête sur « Voilà. ».
- Dans les posts longs, les paragraphes sont inégaux : une ligne, puis quatre phrases d'affilée. La moyenne dépasse 20 mots par phrase.
- La personne parle comme à l'oral : « tout le monde s'en fout », « Je suis censée faire quoi avec ça », « vous êtes des monstres », « alors on a pu discuter en attendant ».
- Les autres existent : un client nommé et ce qu'il a fait, les collègues cités un par un, le candidat dont on rapporte la phrase entre guillemets droits.
- Les chiffres sont bruts et complets (chiffre d'affaires hors taxes, effectif de départ et d'arrivée). Une liste numérotée « 1) 2) 3) » les présente une fois, sans gras ni émoji.
- L'humour porte sur soi : une date qui n'existe pas, citée en direct à la télévision, reprise en post-scriptum.
- Des émojis, mais rares : deux posts sur huit en ont, un ou deux chacun, en fin de phrase. Aucun en début de ligne. Hashtags absents dans cinq posts ; ailleurs, un seul, sauf le sondage qui en met cinq.
- La fin est abrupte ou banale : « Excellente journée à tous », un remerciement, une question qui découle du sujet (« ce sera déjà plus constructif non ? »), un lien nu.
- Majuscules d'insistance, phrases sans verbe, coquilles, double espace. Ces défauts se constatent, ils ne se fabriquent pas.

**Ce que fait une IA**
- Accroche isolée à suspense (« J'ai failli tout arrêter. »), puis une phrase par paragraphe jusqu'en bas.
- Émojis en guise de puces (✅ 🚀 💡 👉), chiffres en émojis, flèches, gras Unicode, cinq hashtags génériques.
- « Ravi de partager », « Et là, tout a changé », « Voici ce que j'ai appris », « 3 leçons », « Spoiler », « La vérité ? », « Ce n'est pas X, c'est Y ».
- Une anecdote sans nom, sans date et sans lieu, dont la morale vaut pour tout le monde. « Et vous, qu'en pensez-vous ? 👇 », « Partagez si vous êtes d'accord ».

**À viser :** une seule chose à dire, celle qu'on raconterait à un collègue. Commencer par ce qui s'est passé. S'arrêter quand c'est dit, même après trois lignes. Zéro émoji par défaut, un ou deux si l'auteur en met d'habitude, jamais en début de ligne. Pas de morale. Une question finale seulement si l'auteur veut vraiment la réponse. Demander avant d'écrire : quand, avec qui, quel chiffre, ce qui a surpris. Sans cette matière, proposer un post plus court, pas une anecdote inventée. Varier d'un post à l'autre : une même recette répétée se remarque sur un fil.

Nettoyage : `--tirets --sans-markdown --sans-typo-fr`. LinkedIn n'affiche pas le Markdown, et personne n'y pose d'insécables à la main.

**Avant :**
> 🚀 J'ai appris une leçon précieuse cette semaine.
>
> Un client m'a dit non.
>
> Et c'est la meilleure chose qui me soit arrivée.
>
> Voici ce que j'en retiens :
>
> ✅ L'écoute avant tout
> ✅ La transparence crée la confiance
> ✅ Chaque échec est une opportunité
>
> Et vous, comment gérez-vous les refus ? 👇
>
> #Vente #Mindset #Leadership

**Après :**
> Un client m'a refusé un devis mardi parce qu'il le trouvait trop détaillé. Quatre pages, 31 lignes, j'en étais assez content. Il m'a dit « je veux savoir combien et quand, le reste je vous fais confiance ». Je lui ai renvoyé la même chose en une demi-page et il a signé jeudi.
>
> Du coup je me demande combien j'en ai perdu comme ça sans qu'on me le dise.

**Après, version courte :**
> Devis de 4 pages refusé mardi. Le même en une demi-page, signé jeudi.

(Exemple fictif.)

---

## 42. Billet de veille SEO (étude commentée)

**Corpus :** huit articles d'Olivier Andrieu publiés sur Abondance de juillet 2017 à octobre 2019, lus dans leur version archivée fin 2019 (liens dans `sources.md`). Sept commentent une étude, le huitième résume l'actualité de la semaine. Pour s'en inspirer, ouvrir un ou deux de ces liens avant d'écrire, de préférence sur un sujet proche.

**Observé chez les humains**
- Un chapeau de deux ou trois phrases donne le résultat et finit souvent sur des points de suspension. Le titre porte la mention « (étude) ».
- Le corps commence par la source : qui a publié, quand, sur combien de cas et dans quels pays.
- Phrases longues, 31 mots en moyenne et 25 en médiane, tenues par des relatives et des parenthèses. Une sur huit fait moins de dix mots.
- La parenthèse sert à tout : préciser un chiffre, donner un avis, glisser une réserve ou une pique. Une trentaine pour 2 100 mots.
- L'auteur dit ce que vaut l'étude, y compris quand elle n'apprend rien : « Rien de très nouveau donc », « pas de grande révolution ». Il signale que le commanditaire a intérêt au résultat.
- Les chiffres viennent en liste, puis un paragraphe dit ce qu'il faut en penser.
- Des chevilles de conversation : « Petit rappel », « Bien sûr », « Ceci dit », « Quoi qu'il en soit », « Bref ». Chacune une fois par article, pas à chaque paragraphe.
- « Nous » pour la rédaction, « on » pour le métier, « vous » pour le lecteur.
- Une exclamation de temps en temps, un émoji dans un article sur trois environ.
- La fin est courte et légère : un conseil de bon sens, un encouragement à patienter. Pas de synthèse.

**Ce que fait une IA**
- Raconte l'étude sans la juger, ou la juge avec des précautions générales (« ces résultats sont à nuancer »).
- Aligne des phrases de même longueur, chacune avec son fait, et ferme chaque paragraphe sur une formule bien ronde.
- Annonce ce qu'elle va dire : « La solution tient en une phrase », « Reste la question qui fâche », « L'astuce consiste à ».
- Oublie de dire qui a payé l'étude, ou le met en note à la fin.
- Empile le jargon de la source, ou l'explique par une définition de dictionnaire.

**À viser :** un spécialiste qui a lu l'étude pour ses lecteurs et leur dit ce qu'il en retient. Régler le niveau sur le public. Pour des marketeurs exigeants, le cas courant d'une veille, supposer les bases connues, garder un ton détendu et leur apprendre quelque chose ; ils doivent tout de même comprendre à la première lecture.

- Nommer la source, son intérêt dans l'affaire et la taille de l'échantillon dès le premier paragraphe.
- N'expliquer que ce que ce public ne pratique pas : une notion de statistique, une méthode d'étude, un sigle neuf. Définir impression, requête, CTR ou robots.txt à des professionnels les fait décrocher. Pour des débutants, expliquer chaque terme à sa première apparition, dans la phrase.
- Dire ce que le résultat change pour le lecteur : budget, acquisition, reporting.
- Prendre un seul exemple concret et le suivre jusqu'aux conseils. Le présenter comme un exemple (« prenons un site qui… »), jamais comme un client réel.
- Employer les mots du métier pour parler des gens : client, prospect, visiteur, internaute, e-commerçant, marque. L'exemple type est une marque ou une boutique en ligne, pas un artisan au nom de métier rare : « un chausseur de Romans » se lit « un chasseur de romans ».
- Ne pas inventer de nom de marque pour l'exemple : un patronyme fictif fait sourire et détourne l'attention. Écrire « une marque de chaussures » ou XXXXX, dans le texte comme dans les figures.
- Garder une seule idée par phrase longue. Si on se perd en la lisant à voix haute, la couper.
- Séparer ce que dit l'étude de ce que l'auteur en déduit (« ce qui suit n'engage que moi »).
- Dire de quoi chaque pourcentage est la part (« 34% du chiffre d'affaires possible » : possible comment ?). Une notion abstraite, comme une marge d'incertitude, demande un exemple chiffré, annoncé comme inventé.
- Répondre à la question que le lecteur se pose juste après le résultat, et finir les conseils par la façon de lire ce qu'on obtient.
- Relire comme quelqu'un qui découvre le sujet et reprendre toute phrase qu'il faudrait lire deux fois.
- Changer d'exemple, d'ouverture et de chute d'un article à l'autre. Une série où chaque billet commence et finit de la même façon se repère aussi vite qu'une phrase toute faite.
- Ne prêter à l'auteur ni souvenir, ni client, ni habitude qu'il n'a pas racontés. « Je conseille » passe, « je vois souvent » demande qu'il l'ait dit.
- Vérifier que deux chiffres voisins ne se contredisent pas aux yeux du lecteur. Un test qui « coûte 14% » à côté d'une courbe qui monte demande une phrase d'explication.
- Garder deux ou trois chevilles au plus. Les empiler donne un pastiche.
- Rouvrir les sources une fois l'article écrit, avant de le valider : retrouver chaque chiffre, nom et date dans le texte d'origine, pas dans un résumé ni dans une version précédente de l'article. Lire aussi la section des limites, qui contient souvent la nuance oubliée. Une source inaccessible se signale.
- Prendre la place qu'il faut. Un sujet technique peut demander dix minutes de lecture ; un raccourci qui perd le lecteur coûte plus cher qu'un paragraphe de plus.

**Illustrer, à chaque article**
- Dessiner l'exemple suivi dans le texte : quelques vignettes simples, numérotées, une phrase courte sous chacune. Le lecteur doit comprendre l'idée sans lire le paragraphe.
- Montrer le résultat principal par une courbe dès qu'il évolue dans le temps. L'histogramme sert à comparer des valeurs fixes, pas à raconter ce qui se passe semaine après semaine.
- Tracer les courbes à partir des données publiées par l'étude, vérifier qu'on retrouve ses chiffres et citer la source sous la figure. Sans données, ne pas inventer de courbe : faire un schéma et écrire « exemple fictif » ou « chiffres inventés ».
- Raconter la courbe dans le texte, ligne par ligne : ce qu'on voit, à quel moment ça change et pourquoi.
- Titrer la figure par ce qu'elle montre, nommer les lignes à côté de leur tracé, donner un texte alternatif et regarder le rendu sur mobile.

Prendre le ton, pas les phrases : ne recopier aucun passage des articles d'origine.

Nettoyage : options par défaut. Le script laisse « 34% » tel quel ; suivre l'usage du site.

**Avant :**
> Une étude récente met en lumière les limites des modèles de marketing mix. En suivant systématiquement leurs recommandations, les entreprises risquent de passer à côté de canaux performants. La solution tient en un mot : l'exploration. Un enseignement précieux pour tous les annonceurs.

**Après :**
> Une intéressante étude de PyMC Labs (l'éditeur de PyMC-Marketing, il faut le savoir avant de lire la suite) s'est penchée sur une question que l'on pose rarement aux prestataires de Marketing Mix Modeling : que se passe-t-il si on fait exactement ce que dit le modèle, semaine après semaine, pendant un an ? Réponse : pas grand-chose de bon, du moins si le modèle s'est trompé au départ sur l'un des canaux...
>
> Petit rappel pour ceux qui ne pratiquent pas la discipline tous les jours : un MMM regarde vos dépenses et vos ventes passées, en déduit ce que rapporte chaque canal, et un optimiseur vous propose ensuite une répartition du budget.

(Texte original. L'étude existe : Orduz et De Rosa, arXiv 2612.13736.)

---

## Registre non listé

Appliquer le catalogue de motifs et les règles fixes de `SKILL.md`, puis se demander qui lit, ce qu'il sait déjà et ce qu'il attend d'un texte de ce genre. Un échantillon de la voix de l'auteur, ou deux ou trois textes humains du même genre publiés avant 2020, donnent le meilleur repère.
