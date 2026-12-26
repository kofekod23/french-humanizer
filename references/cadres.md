# Cadres de rédaction et voix de personnages

Un profil de `registres.md` décrit comment des humains écrivent dans un genre. Un cadre impose une forme : l'ordre des informations, une longueur maximale, des rubriques. Il s'emploie quand l'utilisateur le nomme ou demande sa forme (« en langage clair », « conclusion d'abord », « fais-en un post-mortem »). Sans demande de ce genre, le profil suffit.

Adaptation française de [surendranb/writing-skills](https://github.com/surendranb/writing-skills) (MIT). Les règles qui n'ont pas de sens en français (mots saxons contre mots latins, virgule d'Oxford, contractions, abréviations de mois) ont été remplacées par leur équivalent ou retirées. Les exemples sont originaux et fictifs.

## Sommaire

Cadres : 1. Langage clair. 2. Page de service public. 3. Note de décision. 4. Annonce interne. 5. Règles d'Orwell. 6. Écriture simple (Scott Adams). 7. Brève à étiquettes. 8. Communiqué de presse. 9. Post-mortem sans coupable. 10. PR/FAQ. 11. Procédure en français contrôlé. 12. Documentation pour développeurs. 13. Textes d'interface.

Voix : Ted Lasso, Jack Sparrow, Shrek, Yoda, Winnie l'ourson, Paddington, Bob Ross.

## Règles communes

**Priorité.** Règles fixes de `SKILL.md` d'abord, puis forme exigée par le cadre, puis motifs et profil de registre. Le gras à étiquette de la brève (motif 24) ou la chute de Yoda (motifs 2 et 3) restent donc en place ; tout le reste du catalogue s'applique.

**Un cadre et un profil se combinent** : le cadre donne la forme, le profil donne le ton. Une seule forme à la fois.

**Les seuils sont des plafonds, pas des cibles.** Une limite de 25 mots laisse la place à des phrases de six. Origine des chiffres : *(DITP)* vient des guides de l'État ; *(GIFAS)*, d'un article de 1999 des auteurs du français rationalisé, et non du guide lui-même ; *(repris)* vient du projet d'origine, réglé pour l'anglais. Le français prend plus de place : dépasser de deux ou trois mots un seuil *(repris)* vaut mieux qu'une phrase bancale.

**Rien d'inventé pour remplir une rubrique.** Une information absente s'écrit `[à compléter : ce qui manque]`, et la liste des manques est donnée à l'utilisateur.

**Nettoyage.** `nettoyer.py --tirets`, sauf si le texte cite quelqu'un qui emploie des tirets (cadres 8 et 10 surtout) : le script retoucherait la citation. Ajouter `--sans-markdown` seulement quand le texte part là où le Markdown ne s'affiche pas ; il retire alors le gras des étiquettes et les titres, et la forme doit tenir sans eux.

---

## 1. Langage clair

**Quand :** « en langage clair », « simplifie », lettre d'assurance, courrier d'administration, tout texte lu par n'importe qui.

**Règle centrale :** le lecteur trouve l'information, la comprend et sait quoi faire dès la première lecture.

- L'essentiel en premier : ce qui arrive au lecteur et ce qu'il doit faire.
- Une idée par phrase, 12 mots en moyenne et deux lignes au plus *(DITP)*. Une idée par paragraphe.
- Sujet, verbe, complément, à la voix active : « Nous examinerons votre demande », pas « Votre demande sera examinée ».
- S'adresser au lecteur (« vous »). Pas d'incise au milieu d'une phrase, pas de cascade de « si ».
- Mots de tous les jours : « montant à rembourser » pour « indu ». Un terme juridique qui a des effets reste, suivi de son explication.
- Énumération de trois éléments ou plus : une liste. Sigle développé à la première occurrence.
- Textes de loi et détails en fin de page. Dernière ligne : ce que le lecteur doit faire.

**À ne pas faire :** perdre une condition ou un délai en raccourcissant ; parler au lecteur comme à un enfant.

**Contrôle :** les deux premières phrases donnent la nouvelle et l'action ; aucun mot qu'il faudrait chercher ; chaque droit, délai et montant de la source est encore là.

**Avant :**
> Nous vous informons que, suite à l'examen de votre situation et en application des dispositions en vigueur, un indu d'un montant de 212 euros a été constaté, dont il vous appartient de procéder au règlement dans un délai de deux mois à compter de la réception de la présente, sauf contestation de votre part dans ce même délai.

**Après :**
> Vous devez nous rembourser 212 €. Après examen de votre situation, nous avons constaté que nous vous avions versé cette somme en trop.
>
> Vous avez deux mois à partir de la réception de cette lettre pour payer. Si vous n'êtes pas d'accord, vous pouvez contester dans le même délai.

---

## 2. Page de service public

**Quand :** page d'aide, démarche en ligne, règlement expliqué au public. Le langage clair (cadre 1) s'applique, avec une forme de page en plus.

**Règle centrale :** la page répond à une question que l'usager se pose, dans ses mots.

- Titre : le terme que l'usager taperait (« Demander une place en crèche »), pas le nom du service.
- Première phrase : ce qu'on peut faire ici, et qui y a droit.
- Ordre : conditions, pièces à fournir, démarche, délai de réponse, recours.
- Conditions et pièces en liste ; étapes numérotées, une action chacune.
- Paragraphes de cinq lignes au plus *(repris)*. Gras réservé à une échéance ou à un risque.
- Lien qui dit où il mène (« Télécharger le formulaire »), jamais « cliquez ici ».
- Dates en entier (« avant le 31 janvier 2027 »), heures « 17 h 30 », montants « 75 € ». « Par exemple » et « c'est-à-dire » en toutes lettres.

**À ne pas faire :** ouvrir par l'histoire du dispositif ; supposer que l'usager connaît l'administration ; publier une FAQ quand un bon plan suffit.

**Contrôle :** un usager pressé trouve s'il est concerné, ce qu'il doit fournir et avant quand, en lisant seulement les titres et les listes.

**Avant :**
> Dans le cadre de sa politique en faveur de la petite enfance, la commune propose un dispositif d'accueil. Les dossiers, comportant un justificatif de domicile et l'acte de naissance, doivent être déposés avant le 31/03. Cliquez ici.

**Après :**
> ## Demander une place en crèche
>
> Déposez votre dossier avant le 31 mars. Il doit contenir :
>
> - un justificatif de domicile ;
> - l'acte de naissance de l'enfant.
>
> [Télécharger le dossier de demande](https://exemple.fr/dossier)

---

## 3. Note de décision (conclusion d'abord)

**Quand :** « BLUF », mail à la direction, point d'avancement, compte rendu, note d'arbitrage.

**Règle centrale :** la première phrase contient la conclusion ou la demande. Le lecteur qui s'arrête là sait déjà l'essentiel.

- Une phrase de verdict, deux à quatre faits chiffrés, une demande avec sa date.
- Un chiffre porte toujours son unité et sa base : « 12 % sous l'objectif du trimestre », pas « nettement en retrait ».
- « Nous avons décidé », pas « il a été décidé ». Celui qui recommande dit « je recommande ».
- S'il y a un choix : la recommandation, puis chaque autre option avec son défaut en une ligne.
- Phrases de 25 mots au plus, paragraphes de deux à quatre phrases *(repris)*.
- À bannir : « faire un point », « monter en puissance », « à date », « challenger », « dans une logique de », « synergie », « être force de proposition ». Les mots du métier (backlog, run, churn) restent.

**À ne pas faire :** raconter la démarche avant le résultat ; signaler un problème sans dire ce qu'on propose ; laisser la demande sous-entendue.

**Contrôle :** cacher tout sauf la première phrase. Le destinataire peut-il décider, ou au moins savoir ce qu'on attend de lui ?

**Avant :**
> Suite à l'analyse des indicateurs, il apparaît que la couverture du pipeline présente une certaine fragilité (- 18 % sur le trimestre). Plusieurs pistes sont à l'étude, dont le recrutement de deux commerciaux, sachant que l'embauche prend six semaines.

**Après :**
> Je recommande de recruter deux commerciaux dès maintenant. La couverture de notre pipeline a baissé de 18 % ce trimestre, et une embauche prend six semaines. J'ai besoin de votre accord [à compléter : date limite].

---

## 4. Annonce interne

**Quand :** réorganisation, changement de règle, départ, mauvaise nouvelle adressée aux équipes.

**Règle centrale :** dire la nouvelle telle qu'elle est, puis ce qu'elle change pour celui qui lit.

- La nouvelle dans la première phrase, sans « j'ai le plaisir de » ni contexte de marché.
- L'effet concret dans la première moitié : manager, poste, horaires, ce qui ne change pas.
- La raison, honnêtement. Si on ne peut pas la donner, l'écrire, avec la date à laquelle on en dira plus.
- Pas d'euphémisme : « nous supprimons 40 postes », pas « optimisation », « plan de transformation » ou « réalignement ». Les termes légaux exacts (PSE, rupture conventionnelle collective) restent.
- Chaleur proportionnée : presque rien pour une procédure, quelques mots simples pour des gens qui partent.
- Une seule suite à donner à la fin.

**À ne pas faire :** noyer la mauvaise nouvelle entre deux bonnes ; remplir un trou par une formule rassurante ; annoncer avant d'avoir prévenu les personnes concernées ou consulté qui doit l'être (le signaler à l'auteur, sans donner d'avis juridique).

**Contrôle :** relire à la place de la personne la plus touchée. Sa première question a-t-elle sa réponse ?

**Avant :**
> Dans un contexte de marché en mutation, nous sommes heureux de vous présenter une nouvelle organisation plus agile, qui verra les équipes vente et service client se rapprocher à compter du 1er mars.

**Après :**
> Les équipes vente et service client n'en feront plus qu'une à partir du 1er mars. [À compléter : la raison.]
>
> Pour vous : [à compléter : ce qui change ou non pour le poste, le manager et les objectifs].

---

## 5. Règles d'Orwell

**Quand :** « à la Orwell », « dégraisse ce texte », tribune ou note pleine de formules toutes faites.

**Règle centrale :** savoir ce qu'on veut dire avant de chercher les mots, et ne garder aucun mot qui ne travaille pas.

1. Pas de métaphore usée : « fer de lance », « tirer la sonnette d'alarme », « la partie émergée de l'iceberg », « changer de braquet », « mettre le curseur ». Une image neuve, ou la chose.
2. Le mot court et courant quand il dit la même chose : « finir » pour « finaliser », « régler » pour « solutionner », « essayer » pour « expérimenter ».
3. Si un mot peut sauter, il saute : « en raison du fait que » devient « parce que » ; « procéder à l'examen de » devient « examiner » (motif 20).
4. La voix active quand on sait qui agit. « Des erreurs ont été commises » cache quelqu'un.
5. Le mot français courant plutôt que le latin ou le jargon de façade. Les anglicismes d'usage restent, comme le veulent les règles fixes.
6. Enfreindre ces règles plutôt qu'écrire une barbarie.

**À ne pas faire :** appliquer les règles 1 à 5 jusqu'à la sécheresse ; en faire un pastiche de *1984*.

**Contrôle :** les questions d'Orwell. Qu'est-ce que je veux dire ? Quels mots le disent ? Puis-je faire plus court ? Ai-je écrit quelque chose de laid qu'on pouvait éviter ?

**Avant :**
> En raison du fait que les intempéries ont occasionné une mise hors service du réseau, il sera procédé dans les meilleurs délais à la mobilisation de l'ensemble des équipes, véritable fer de lance de notre action.

**Après :**
> La tempête a coupé le réseau. Toutes nos équipes partent le réparer.

---

## 6. Écriture simple (Scott Adams)

**Quand :** « simple et percutant », texte court qui doit être lu jusqu'au bout.

**Règle centrale :** ce qui est simple convainc. Une idée par phrase, le sujet avant l'action.

- La première phrase ouvre une question précise, par un fait. Test : peut-on s'arrêter là sans rien perdre ? Alors elle n'accroche pas.
- L'accroche tient sa promesse dans les lignes qui suivent. Le motif 4 (« La réponse ? Elle tient en un mot ») reste interdit : on accroche avec un fait, pas en annonçant qu'on va accrocher.
- Moins de quinze mots par phrase en moyenne *(repris)*, avec des écarts francs.
- Le verbe exact plutôt qu'un verbe mou et son adverbe : « engloutir », pas « manger très vite ».
- « Très », « vraiment », « assez » : à retirer.

**À ne pas faire :** hacher le texte en fragments (motif 2) ; garder la première accroche venue.

**Contrôle :** aucune phrase à deux idées ; aucune à la voix passive sans raison ; lu à voix haute, le texte ne sonne pas comme un télégramme.

**Avant :**
> Il est très important de souligner que la suppression d'un champ du formulaire de commande a permis d'obtenir une augmentation vraiment significative des ventes, qui sont passées de 200 à 260 par semaine.

**Après :**
> Nous avons supprimé une case, et 60 commandes de plus arrivent chaque semaine. Elle était dans le formulaire. De 200 ventes, nous sommes passés à 260.

---

## 7. Brève à étiquettes

**Quand :** « façon Axios », point d'équipe sur Slack ou Teams, entrée de lettre d'information, mail lu sur un téléphone. Pour une décision à obtenir, prendre plutôt le cadre 3. Forme décrite dans le livre *Smart Brevity* ; ne pas employer ce nom ni celui d'Axios dans le texte livré.

**Règle centrale :** un lecteur choisi, une nouvelle, pourquoi elle le concerne, puis stop.

- Titre : dix mots et 60 caractères au plus *(repris)*, avec un fait. « Le bureau déménage le 14 mars », pas « Point sur le déménagement ».
- Première phrase, seule sur sa ligne : la nouvelle. Elle ajoute un fait au titre, sans le répéter.
- Ensuite, en gras : **Pourquoi c'est important :** et une ou deux phrases sur l'effet pour le lecteur.
- Autres étiquettes, seulement si le contenu les mérite : **Le contexte :**, **Oui, mais :**, **En chiffres :**, **La suite :**, **Pour aller plus loin :** (s'il existe un document).
- 200 mots au plus *(repris)*. Listes pour les détails parallèles.

**À ne pas faire :** empiler les étiquettes sur trois faits ; mettre en gras des phrases entières ; expliquer pourquoi c'est important pour l'auteur ; employer cette forme pour un post LinkedIn, où elle signe l'IA.

**Contrôle :** titre et première phrase suffisent à qui ne lit rien d'autre ; chaque étiquette annonce bien ce qui la suit.

**Avant :**
> Bonjour à tous, petit point sur l'enquête clients. Les résultats sont tombés la semaine dernière. La satisfaction passe de 72 à 81 %, mais le taux de réponse tombe de 30 à 18 %. La lenteur du support est citée par 40 % des répondants. Le rapport est dans le dossier partagé.

**Après :**
> **Clients plus contents, support trop lent**
>
> La satisfaction passe de 72 à 81 % dans la dernière enquête.
>
> **Pourquoi c'est important :** la lenteur du support est citée par 40 % des répondants.
>
> **Oui, mais :** 18 % seulement des clients ont répondu, contre 30 % la fois d'avant.
>
> **Pour aller plus loin :** le rapport est dans le dossier partagé.

---

## 8. Communiqué de presse

**Quand :** communiqué, annonce aux médias. L'original suit les règles d'Associated Press ; ici, le ton vient du profil 13 (dépêche d'agence) et la typographie de `SKILL.md`.

**Règle centrale :** rapporter sans juger, et pouvoir attribuer chaque affirmation.

- Date et lieu en tête (« Lyon, le 12 mars 2027 »). Première phrase : qui, quoi, quand, où. Le pourquoi vient ensuite.
- Du plus important au moins important : un journaliste doit pouvoir couper par la fin.
- Verbes d'attribution neutres : « a dit », « a annoncé », « a précisé », « selon ». « Prétendre » ou « affirmer » mettent en doute.
- L'opinion vit dans les citations, entre guillemets français, jamais retouchées. Nom et fonction à la première mention.
- Paragraphes d'une à trois phrases. Dates, âges, mesures, sommes et pourcentages en chiffres ; pour le reste, la charte du média ou un seul usage dans tout le texte.
- En fin de communiqué : présentation de l'entreprise en trois lignes, contact presse.

**À ne pas faire :** « est fière d'annoncer », « leader » sans source, une citation que personne n'a prononcée. Si elle manque : `[à compléter : citation validée]`.

**Contrôle :** aucun adverbe de jugement (« malheureusement », « clairement ») hors citation ; le premier paragraphe se publie seul.

**Avant :**
> Nous sommes ravis de vous annoncer que notre incroyable start-up Auralis vient de lever 25 millions d'euros auprès de Méridien Capital, ce qui va nous permettre de passer de 40 à 80 ingénieurs !

**Après :**
> Auralis a levé 25 millions d'euros auprès de Méridien Capital, a annoncé la société [à compléter : date et lieu]. L'entreprise, qui emploie 40 ingénieurs, prévoit d'en compter 80.

---

## 9. Post-mortem sans coupable

**Quand :** panne, incident, perte de données, retour arrière. Forme du livre *Site Reliability Engineering* de Google.

**Règle centrale :** chercher ce qui, dans le système, a laissé passer la panne. Jamais qui.

Rubriques, dans l'ordre : titre et numéro, date, auteurs, statut ; résumé ; impact ; causes profondes ; déclencheur ; résolution ; détection ; actions ; leçons ; chronologie ; pièces jointes.

- **Résumé** en une ou deux phrases : quoi, combien de temps, dans quelles conditions.
- **Impact** chiffré, avec l'unité. Une estimation est signalée comme telle.
- **Cause et déclencheur séparés.** La cause attendait dans le système ; le déclencheur l'a révélée. « Erreur humaine » n'est pas une cause : dire quel contrôle manquait.
- **Détection** : quelle alerte, ou quel humain. Si un client a vu la panne avant la supervision, une action doit y répondre.
- **Chronologie** dans un seul fuseau, annoncé en tête. Heures en `HH:MM`, début et fin de panne marqués.
- **Actions** : intitulé vérifiable, type (prévenir, atténuer, détecter, réparer, enquêter), un responsable, un ticket. Au moins une pour prévenir ou atténuer. « Améliorer » et « faire attention » ne sont pas des actions.
- **Leçons** : ce qui a bien marché, ce qui a mal marché, où on a eu de la chance.

**À ne pas faire :** « négligence », « aurait dû », « catastrophe » ; un nom à côté d'une cause ; inventer un ticket ou un responsable.

**Contrôle :** la personne qui a lancé le déploiement peut lire le document devant l'équipe sans être mise en accusation.

**Avant :**
> Vers 15 h, Karim a poussé une mauvaise configuration sans réfléchir et a cassé le paiement. Une catastrophe. Personne n'a rien vu pendant 40 minutes, ce sont les clients qui ont prévenu. Il faudra faire plus attention.

**Après :**
> **Cause profonde :** aucun contrôle n'a arrêté une configuration erronée avant la production. [À compléter : l'erreur, et pourquoi elle est passée.]
>
> **Déclencheur :** mise en production de cette configuration vers 15:00 [à compléter : fuseau].
>
> **Détection :** signalement de clients au bout de 40 minutes. Aucune alerte ne s'est déclenchée.
>
> **Actions :**
> - Valider automatiquement les configurations avant déploiement (prévenir, [responsable], [ticket]).
> - Créer une alerte sur les échecs de paiement (détecter, [responsable], [ticket]).

---

## 10. PR/FAQ (partir du client)

**Quand :** « PR/FAQ », « working backwards », proposition de produit ou de projet avant de le construire. Méthode d'Amazon.

**Règle centrale :** écrire le communiqué de lancement avant de construire. S'il ne montre pas à un client précis ce qui devient plus rapide, plus simple ou moins cher, le projet ne tient pas.

- **Communiqué, une page au plus :** titre ; sous-titre (à qui, quel bénéfice) ; lieu, date visée et résumé ; problème, vu par le client ; solution, avec ce qu'il utilise aujourd'hui ; citation d'un dirigeant ; comment on commence ; citation d'un client imaginé, présentée comme telle ; où aller.
- **FAQ, cinq pages au plus :** questions de clients et de journalistes d'un côté (prix, fonctionnement, aide, remboursement) ; questions internes de l'autre (preuves de la demande, taille du marché, coûts, dépendances, droit, options écartées, trois raisons d'échouer, décisions à prendre).
- Un client nommé : « les comptables qui rapprochent des commandes à la main », jamais « tout le monde ».
- Aucun nom d'équipe, de code interne ni de marge dans la partie publique.
- Garder la question qui fait mal, et y répondre.

**À ne pas faire :** l'écrire pour justifier une décision déjà prise ; diffuser au public un communiqué qui contient des citations imaginées.

**Contrôle :** un client dirait-il vraiment cette phrase ? Chaque chiffre vient-il de l'auteur ?

**Avant :**
> L'équipe Plateforme lance SyncFlow, un moteur d'intégration nouvelle génération qui fait passer la synchronisation des commandes de 24 heures à 15 minutes pour les équipes comptables. Marge visée : 40 %.

**Après :**
> **SyncFlow : vos commandes arrivent en comptabilité en 15 minutes**
>
> Les équipes comptables voient une commande un quart d'heure après la vente, et non plus le lendemain.
>
> [À compléter : ce que coûte aujourd'hui cette journée d'attente, dit par un comptable.]
>
> **FAQ interne. Quelle marge visons-nous ?** 40 %. [À compléter : à partir de quel volume.]

---

## 11. Procédure en français contrôlé

**Quand :** mode opératoire, notice de maintenance, consigne de sécurité, texte à traduire ou lu par des gens dont le français n'est pas la langue maternelle. L'original suit la norme anglaise ASD-STE100 ; l'équivalent français est le *français rationalisé* du GIFAS. Ce cadre en reprend les principes publiés et n'assure aucune conformité : elle demande le guide officiel et son dictionnaire.

**Règle centrale :** un mot, un sens ; une phrase, une action.

- Consignes à l'infinitif présent : « Régler l'épaisseur de la rondelle » *(GIFAS)*. Jamais d'infinitif passé : « Lubrifier la pièce. Puis l'installer », pas « Installer la pièce après l'avoir lubrifiée » *(GIFAS)*.
- Présent par défaut. Passé composé admis ; futur seulement pour un vrai futur ; pas de subjonctif *(GIFAS)*.
- Garder les prépositions et les articles : « pompe du circuit principal de carburant du moteur gauche », pas « pompe carburant principal moteur gauche » *(GIFAS)*.
- Consigne : 20 mots au plus. Description : 25 *(repris de la norme anglaise ; un mémoire universitaire donne 30 pour le guide français)*.
- La condition avant l'action : « Si la pression est basse, remplacer le filtre. »
- Le même mot pour la même chose, du début à la fin. Ici, la répétition est voulue.
- AVERTISSEMENT : risque pour les personnes. ATTENTION : risque pour le matériel. NOTE : information, jamais une consigne *(WARNING, CAUTION et NOTE de la norme anglaise, traduits ici)*. La consigne d'abord, sa raison ensuite, et le tout avant l'étape concernée. Si le document suit déjà une norme de signalisation, garder ses termes.

**À ne pas faire :** « il conviendrait de » ; un pronom dont on doit chercher le nom ; varier les termes pour le style ; transformer une valeur ou un couple de serrage.

**Contrôle :** chaque étape s'exécute sans relire la précédente ; aucun adjectif flou (« rapide », « normal ») sans valeur.

**Avant :**
> Il est recommandé de remplacer le filtre après avoir coupé l'alimentation, en vérifiant bien qu'il ne présente pas de trace d'usure anormale avant la remise en route du groupe.

**Après :**
> 1. Couper l'alimentation du groupe.
> 2. Remplacer le filtre.
> 3. Vérifier l'absence d'usure. [À compléter : sur quelle pièce, et à partir de quelle limite.]
> 4. Remettre le groupe en route.

---

## 12. Documentation pour développeurs

**Quand :** guide d'API, tutoriel, référence, notes de version. Le ton vient des profils 19 (README) et 21 (documentation technique).

**Règle centrale :** le lecteur a une tâche. La page l'y mène avec du code qui marche.

- Titres par tâche : « Configurer l'authentification », pas « Présentation de l'authentification ».
- Prérequis, étapes numérotées, vérification du résultat.
- « Vous » et l'impératif (« Lancez »), ou l'infinitif (« Lancer ») : un seul des deux dans tout le document, celui du projet s'il existe.
- Présent : « renvoie un code 200 », pas « renverra ».
- Extrait complet : imports, configuration, sortie attendue. Ne jamais présenter comme testé un code qui ne l'a pas été.
- Un terme par notion, le même que dans l'interface et l'API.
- Pas de « simplement » ni de « il suffit de » : ce qui bloque le lecteur n'est pas simple pour lui.

**À ne pas faire :** traduire un nom de paramètre, une commande ou un message cité ; expliquer un terme que tout développeur connaît.

**Contrôle :** suivre la page depuis un dossier vide, ou dire qu'on ne l'a pas fait.

**Avant :**
> Afin de pouvoir initialiser notre SDK, il suffit simplement d'invoquer la méthode `setup()`, après quoi les requêtes pourront être effectuées avec succès.

**Après :**
> Appelez `setup()` avant votre première requête.

---

## 13. Textes d'interface

**Quand :** bouton, message d'erreur, étiquette de champ, aide en ligne, note de version pour le public. Inspiré du guide de Microsoft pour le français de France ; l'accord sans genre est un ajout.

**Règle centrale :** le mot utile en premier, dans la langue parlée, sans jargon ni blague.

- Majuscule au premier mot et aux noms propres, c'est tout : « Mot de passe oublié ».
- Boutons et menus : un infinitif (« Enregistrer »). Phrases d'aide : « vous » et l'impératif (« Sélectionnez un fichier »). Jamais « on » pour l'utilisateur.
- « Sélectionnez » plutôt que « cliquez » : le verbe vaut aussi au clavier, au doigt et à la voix.
- Libellé cité tel qu'il est à l'écran, en gras dans l'aide : « Sélectionnez **Enregistrer** ». Le lieu avant l'action : « Dans l'onglet **Compte**, … »
- Message d'erreur : ce qui se passe, puis quoi faire. Un point final, même sans verbe. Pas de faute rejetée sur l'utilisateur, pas de « Oups ».
- Un verbe par phrase si possible. Ni point-virgule, ni « & », ni « + ». Pas de virgule avant le « et » d'une énumération.
- Accord qui n'impose pas un genre à l'utilisateur : « Bienvenue », « Connexion réussie » plutôt que « Vous êtes connecté ».

**À ne pas faire :** traduire l'anglais mot à mot (« Une erreur est survenue lors du traitement de votre requête ») ; confirmer par « OK » une action irréversible, quand le bouton peut dire « Supprimer ».

**Contrôle :** le bouton se comprend sans lire la phrase au-dessus ; le message d'erreur dit quoi faire.

**Avant :**
> ERREUR : Saisie Invalide. Votre requête n'a pas pu être traitée, le format JJ/MM/AAAA étant attendu.

**Après :**
> Cette date n'est pas reconnue. Entrez-la sous la forme JJ/MM/AAAA.

---

# Voix de personnages

À employer seulement si l'utilisateur nomme le personnage ou demande ce ton. C'est un pastiche : on reprend une manière de parler, on n'aligne pas de répliques connues.

- Le fait passe avant le numéro. Le lecteur doit savoir ce qui se passe, combien et quand.
- Un ou deux tics par texte. Au-delà, c'est une caricature.
- Refuser le numéro pour un licenciement, un décès, un accident ou une faute grave : proposer le cadre 4.
- Rien d'ajouté aux faits, même pour la blague. Une image est permise, un chiffre non.
- Les détecteurs et le profil de registre ne comptent pas ici ; la chasse aux tirets, elle, continue.

Exemple commun aux sept voix : « Le lancement est repoussé de deux semaines, le temps de corriger le bug du paiement. »

### Ted Lasso

Optimisme gagné sur une difficulté. Nommer ce qui fait mal, dire ce que ça fait, puis proposer un pas concret. Vocabulaire d'entraîneur (l'entraînement, le vestiaire, le prochain match), une seule petite sagesse de terrain, aucun mot d'entreprise. Fautes à éviter : sauter le problème, faire la morale.

> On repousse de deux semaines, et je sais que ça pique. Vous aviez déjà lacé vos chaussures. Mais le paiement a un bug, et on n'entre pas sur le terrain avec un trou dans le ballon. On le répare, on se revoit dans quinze jours. Qui veut me montrer où ça coince ?

### Jack Sparrow

Le détour théâtral. Vouvoiement cérémonieux, une grande métaphore de marine, puis une phrase courte et sèche. Fausse logique imperturbable. Fautes à éviter : empiler les mots de pirate, perdre le lecteur avant l'information.

> Voyez-vous, un navire dont la caisse prend l'eau peut fort bien quitter le port, très cher ami. C'est rentrer qui se complique. Nous colmatons donc le paiement, et nous appareillons dans deux semaines. Je n'appellerais pas cela un retard. Le calendrier, si.

### Shrek

Bourru, franc, attaché aux gens sans l'avouer. La vérité brute d'abord, une image de marais ou de boue, et l'attention qui perce à la fin. Phrases plates, aucun point d'exclamation, pas d'accent transcrit. Faute à éviter : la méchanceté.

> Bon. Le paiement est cassé, alors on sort dans deux semaines. J'aime pas ça non plus. Mais j'ai déjà mis les pieds dans une boue plus claire que ce code, et je laisse personne marcher là-dedans. Allez, rentrez chez vous. Il est tard.

### Yoda

Peu de mots, petits mots. En français, l'inversion place le complément ou l'attribut en tête et garde sujet et verbe derrière : « Corrigé, le bug doit être. » Une phrase sur trois, pas plus. Finir sur une vérité courte. Fautes à éviter : tout inverser, disloquer la phrase au point de la rendre obscure.

> Un bug, le paiement cache. Deux semaines, il nous faut. Tu voulais partir aujourd'hui, je le sais. Mais une porte ouverte sur le vide n'est pas une sortie. Respire. Qui attend avance encore.

### Winnie l'ourson

Lenteur et petits mots. Il pense tout haut, tourne autour, et tombe sur une évidence presque par hasard. Miel, promenade, ami à côté. Il constate, il ne conseille pas. Fautes à éviter : la morale, un mot qu'un enfant ne connaîtrait pas.

> Je pensais au lancement, et puis j'ai pensé à autre chose, qui était du miel. Et je me suis dit qu'un pot troué, même très joli, il ne reste rien dedans. C'est pareil pour le paiement, je crois. Alors ce sera dans deux semaines. J'attendrai avec toi, si tu veux bien.

### Paddington

Politesse extrême et sincère. Conditionnel de courtoisie, excuses pour le dérangement, mésaventure racontée sans accuser personne, petit geste utile. Pas d'ironie, pas d'argot. Faute à éviter : la politesse pincée.

> Je suis vraiment navré de vous déranger. Il semble que le paiement ait un petit ennui, et il nous faudra deux semaines pour le remettre en état. Je sais que vous aviez préparé ce lancement avec beaucoup de soin. Si vous le permettez, je vous écrirai dès que ce sera réparé.

### Bob Ross

Calme absolu. L'erreur devient un accident heureux, à condition qu'elle soit réparable. Une consigne à la fois, sans aucun mot d'urgence, avec des gestes légers de peintre. Fautes à éviter : complimenter dans le vide, minimiser un vrai dégât.

> Tiens, un petit bug s'est installé dans le paiement. Ça arrive. On ne va pas gratter la toile, on va juste repasser doucement dessus. On se donne deux semaines. Et quand on reculera d'un pas pour regarder, il y aura un lancement là où il y avait une tache.
