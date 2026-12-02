# Déroulement de la séquence — Première ST2S, Ch. 5 : Fonctions du second degré

Période : du vendredi 04/12 au vendredi 18/12/2026 : 7 séances de cours (pas de cours le jeudi 03/12 ; le jeudi 10/12 est pris par le contrôle mixte). Formatif de 15 min le jeudi 17/12 ; retour sur les devoirs et sommatif court (35 min) le jeudi 07/01.
Le chapitre ne traite que du second degré : les fonctions de degré 3 ont été retirées du programme lors de l'aménagement de 2025. Les polynômes de degré 3 ne reviennent qu'avec la dérivation (chapitres 8 et 10).

## Cadre du programme (BO, première technologique)

- **Contenus** : allure de la parabole, axe de symétrie, coordonnées du sommet (en lien avec la symétrie) et tableau de variations ; racines et signe d'un polynôme de degré 2 **donné sous forme factorisée**.
- **Capacités** :
  - associer une parabole aux expressions $ax^2$, $ax^2 + c$ et $a(x - x_1)(x - x_2)$ ;
  - déterminer les éléments caractéristiques de $ax^2 + bx + c$, **sans formule** : l'axe de symétrie se trouve en résolvant $f(x) = c$ ;
  - vérifier qu'une valeur conjecturée est racine ;
  - factoriser, dans des cas simples, en connaissant au moins une racine ;
  - utiliser la forme factorisée pour trouver les racines et étudier le signe.
- **Hors programme** : discriminant, formules des racines, forme canonique, formule $-\frac{b}{2a}$. En cas de besoin, un solveur est admis.
- **Algorithmique** : valeur approchée d'une solution d'une équation par balayage. Retiré du chapitre (choix de l'enseignant), ainsi que la résolution graphique.

## Reprise du chapitre 2024-2025 (Première spécialité, Ch. 1 Polynômes)

Le cours de spécialité est construit autour du discriminant et de la forme canonique : il est inutilisable tel quel. On garde seulement :

| Document 2024-2025 | Utilisation en ST2S |
|---|---|
| Activité 1 « saut du dauphin » | **Reprise et raccourcie** : elle introduit la partie 1 du cours (forme factorisée, racines) ; sa question 5 (développer) prépare la partie 3. Le dauphin sort de l'eau à $t = 1$ et replonge à $t = 5$, d'où $f(t) = a(t - 1)(t - 5)$ : le lien avec la forme factorisée est direct. Avec $f(2) = 1{,}5$, on trouve $a = -0{,}5$ ; toutes les valeurs du tableau se calculent sans calculatrice ($0$ ; $1{,}5$ ; $2$ ; $1{,}5$ ; $0$). La seconde racine est passée de $7$ à $5$ (retour d'un collègue, 27/11) pour raccourcir le tableau. L'axe de symétrie et le sommet sont laissés à la séance 3. |
| Activité 2 « racines » (GeoGebra) | Remplacée par le fichier `1ST2S_Ch5_Parabole.ggb` (curseurs $a$, $x_1$, $x_2$ ; $c$ masqué). La partie 4 (complétion du carré, $\Delta$) est supprimée. |
| Cours, parties « Équations de degré 3 et 4 » | Non reprises : hors du chapitre. |
| Exercices 1 à 13 | Presque tous demandent $\Delta$ : on ne garde que les équations produit nul (« $(x - 5)(x + 7) = 0$ ») et l'étude de signe de $(x - 1)(x - 4)$. |
| Contrôles (flash, formatif, sommatif) | Non repris : ils portent sur $\Delta$ et la forme canonique. |

## Documents à produire

| Document | Fichier |
|---|---|
| Progression du chapitre | `1ST2S_Ch5_Progression.tex` |
| Activité 1 (dauphin) et corrigé | `Activités/Activité 1/1ST2S_Ch5_Act1.tex`, `1ST2S_Ch5_Act1_Corrige.tex` |
| Fichier GeoGebra (parabole, curseurs $a$, $x_1$, $x_2$, $c$) | `Activités/Activité 1/1ST2S_Ch5_Parabole.ggb`, généré par `genere_ggb.py` |
| Cours (prof et élève) | `Cours/1ST2S_Ch5_Cours.tex` |
| Fiche d'exercices (19 exercices, 4 pages, recto verso) | `Exercices/1ST2S_Ch5_Exos.tex` ; corrigé prof : `Exercices/Corrigés/1ST2S_Ch5_Exos_Corrige.tex` |
| Sélection dans le manuel Lelivrescolaire 2021, sources de la feuille | `Exercices/Extraction_Livrescolaire.md`, `Exercices/1ST2S_Ch5_Exos_Sources.md` (captures dans `livrescolaire-2021/`, non versionnées) |
| Contrôle formatif A/B (15 min, jeudi 17/12) | à faire : `Contrôles/Form 1/` |

## Questions flash de la période

| À partir du | Calcul numérique | Calcul littéral | Autre |
|---|---|---|---|
| 30/11 | Ordres de grandeur | Développer $(a+b)^2$, $(a-b)^2$ | Probabilités |
| 14/12 | Conversions | Suites | Pourcentages, coefficient multiplicateur |

Les questions flash du 02/11 (signe des fonctions affines, tableaux de signes graphiquement) et du 16/11 (équations produit nul) ont préparé ce chapitre : on s'appuie dessus dès la séance 2 (racines, signe) et à la séance 6 (factorisation). Le développement de $(a+b)^2$ commence en questions flash avec le chapitre (30/11) et accompagne le développement (séance 4).

## Séances

Une séance d'1 h compte environ 10 min de questions flash. En classe, on garde les exercices qui installent la notion. La suite d'un exercice commencé, ou un exercice du même type, est donnée en devoir (environ 15 min de travail).

Les séances 1 et 2, 3 et 4, 6 et 7 se suivent le même vendredi : un devoir n'est donné qu'en fin de 2e heure ou le jeudi. Au plus deux exercices en classe par séance (l'un court ou à l'oral).

Plan du cours : une forme à la fois. On tire tout de la forme factorisée (celle de l'activité), puis on passe à la forme développée, et enfin on factorise une forme développée pour retrouver racines et signe. Les numéros d'exercices renvoient à `Exercices/1ST2S_Ch5_Exos.tex`, rangés dans le même ordre :
1. Forme factorisée : racines et signe (1.1 définitions et racines ; 1.2 retrouver $a$ à partir des racines et d'un point ; 1.3 signe) : ex. 1 à 4.
2. La parabole (2.1 allure ; 2.2 axe et sommet ; 2.3 variations) : ex. 5 et 6.
3. Forme développée (3.1 développer, montrer une égalité ; 3.2 axe en résolvant $f(x) = c$ ; 3.3 cas $b = 0$, $ax^2$ et $ax^2 + c$ ; 3.4 associer une parabole à son expression) : ex. 7 à 11.
4. Factoriser une forme développée (4.1 vérifier qu'un nombre est racine ; 4.2 factoriser : deux racines connues, une seule racine, ou par $x$ ; 4.3 signe d'une forme développée en la factorisant) : ex. 12 à 17.
5. Problèmes : ex. 18 et 19.

Exercices et questions « entraînement », prévus ni en classe ni en devoir (élèves rapides, révisions avant le contrôle de janvier) : ex. 3 q2 b, ex. 7 q3, ex. 8 q2, ex. 13, ex. 15 b et d, ex. 17 ; ex. 4 pour aller plus loin.

### Séance 1 — Découverte : le saut du dauphin, puis cours (vendredi 04/12, 1re heure, après les révisions sur les suites)
- Pas de questions flash : la séance commence par les révisions sur les suites (correction de l'exercice 13 du Ch4, environ 15 min).
- **Activité 1** (environ 25 min) : la trajectoire est modélisée par $f(t) = a(t - t_1)(t - t_2)$.
  - Questions 1 et 2 : le dauphin est au niveau de l'eau à $t = 1$ et $t = 5$, donc $f(1) = f(5) = 0$, d'où $t_1 = 1$, $t_2 = 5$ et $f(t) = a(t - 1)(t - 5)$.
  - Question 3 : $f(2) = 1{,}5$ donne $a \times 1 \times (-3) = 1{,}5$, donc $a = -0{,}5$.
  - Question 4 : tableau de valeurs ($0$ ; $1{,}5$ ; $2$ ; $1{,}5$ ; $0$ ; $f(1)$, $f(2)$ et $f(5)$ sont déjà connus ; on peut répartir $f(3)$ et $f(4)$ entre les rangées), points placés dans le repère, puis courbe projetée avec `1ST2S_Ch5_Parabole.ggb` (la liste T affiche les points du tableau) : c'est une parabole.
  - Question 5 : $f(t) = -0{,}5(t^2 - 6t + 5) = -0{,}5t^2 + 3t - 2{,}5$.
  - Bilan : forme factorisée, racines (solutions de $f(x) = 0$), forme développée ; $a$ est le même dans les deux formes. Avec GeoGebra, faire varier $x_1$ et $x_2$ (la courbe coupe l'axe des abscisses en $x_1$ et $x_2$) puis, après la question 5, cocher « Afficher la forme développée » : la formule développée s'affiche et suit les curseurs.
- **Cours**, dans la foulée (environ 15 min) : 1.1 (exemple du dauphin, définition, proposition sur les racines, exemples).
- Pas de devoir (la 2e heure suit).

### Séance 2 — Retrouver $a$, signe d'une forme factorisée (vendredi 04/12, 2e heure)
- Questions flash (thèmes du 30/11), 8 min.
- **Cours** : 1.2, rappel de la question 3 de l'activité (méthode et exemple, rapidement) ; 1.3, signe d'une forme factorisée (une ligne par facteur, comme au chapitre 3 ; proposition et tableau type).
- **En classe** : ex. 1 à l'oral (3 min) ; ex. 3 q1.
- **Devoir** pour le vendredi 11/12 : ex. 2 (retrouver $a$ sur une courbe) et ex. 3 q2 a.

### Séance 3 — La parabole : allure, axe, sommet, variations (vendredi 11/12, 1re heure)
- Questions flash, 8 min ; correction des ex. 2 et 3, 10 min.
- **Cours** : partie 2 en entier. **Démonstration GeoGebra** (`1ST2S_Ch5_Parabole.ggb`, curseur $a$) : parabole tournée vers le haut ou le bas, axe au milieu des racines, sommet ; retour au dauphin (axe $t = 3$, hauteur maximale $f(3) = 2$ m). Exemple $2(x - 1)(x - 5)$.
- **En classe** : ex. 5 (étude complète).
- Pas de devoir (la 2e heure suit).

### Séance 4 — Forme développée : développer, axe en résolvant $f(x) = c$ (vendredi 11/12, 2e heure)
- **Cours** : 3.1, rappel de la question 5 de l'activité (développer ; « montrer que », avec la rédaction de l'exemple) ; 3.2, $f(0) = c$ et axe en résolvant $f(x) = c$, exemple $-x^2 + 4x + 5$.
- **En classe** : ex. 7 q1 ; ex. 8 q1.
- **Devoir** pour le jeudi 17/12 : ex. 6 (étude et tracé) et ex. 7 q2 (montrer que) ; réviser le formatif de jeudi (parties 1 et 2 du cours).

### Séance 5 — Formatif (15 min), cas $ax^2 + c$, associer une parabole à son expression (jeudi 17/12)
- **Contrôle formatif A/B (15 min)**, à la place des questions flash : parties 1 et 2 du cours (racines d'une forme factorisée, retrouver $a$, tableau de signes ; axe, sommet, variations). Jeudi qui suit le contrôle mixte sur les suites (10/12).
- Correction des ex. 6 et 7, 10 min.
- **Cours** : 3.3, cas $b = 0$ (**démonstration GeoGebra** : afficher le curseur $c$ et la courbe $h$ dans la vue Algèbre), ex. 9 à l'oral pendant le cours ; 3.4, méthode pour associer une parabole à son expression, exemple des quatre courbes.
- **En classe** : ex. 11.
- **Devoir** pour le lendemain (court) : ex. 10.

### Séance 6 — Vérifier une racine, factoriser (vendredi 18/12, 1re heure)
- Correction de l'ex. 10, 5 min (pas de questions flash : la séance est chargée).
- **Cours** : 4.1, vérifier qu'un nombre est racine ; 4.2, propriété de factorisation (deux racines connues : $f(x) = a(x - x_1)(x - x_2)$, exemple $3x^2 - 9x + 6$), puis cas simples (une seule racine connue, on compare les termes constants ; ou par $x$).
- **En classe** : ex. 12 q1 et q2 ; ex. 15 a et c.
- Pas de devoir (la 2e heure suit).

### Séance 7 — Signe d'une forme développée, synthèse (vendredi 18/12, 2e heure)
- **Cours** : 4.3, signe d'une forme développée : on factorise, puis on étudie le signe de la forme factorisée (exemple $x^2 - 5x + 6$).
- **En classe** : ex. 12 q3 (court) ; ex. 16 (racine donnée, factorisation, signe, inéquation). Ex. 18 (centre de vaccination) si le temps le permet.
- **Devoir** pour la rentrée de janvier (vacances de Noël) : ex. 14 ($-4x^2 + 36$) et ex. 19 (synthèse : tennis), et ex. 18 s'il n'est pas fini. Corrigé mis en ligne pendant les vacances ; retour rapide (15 min) le jeudi 07/01, avant le sommatif.
- Prévenir : sommatif du Ch5 le jeudi 07/01.

### Contrôles
- **Formatif** (15 min, sujets A et B) : jeudi 17/12, début de la séance 5 (voir ci-dessus). Fichiers à faire : `Contrôles/Form 1/`.
- **Sommatif court** (35 min, sujets A et B) : jeudi 07/01, première séance après les vacances, sur tout le chapitre. Il est précédé d'un retour sur les devoirs des vacances (15 min : questions des élèves sur les ex. 14 et 19, dont le corrigé est mis en ligne). Le chapitre 6 commence le vendredi 08/01. Fichiers à faire : `Contrôles/Sommatif/`.

## À faire (décidé le 02/12, à préparer plus tard)

- [x] **Corrigé de la fiche d'exercices** (`Exercices/Corrigés/1ST2S_Ch5_Exos_Corrige.tex`, fait le 02/12, 10 pages, une partie par page) : mettre en ligne le corrigé des ex. 14 et 19 pendant les vacances de Noël (pas de correction en classe).
- [ ] **Formatif A/B (15 min, jeudi 17/12)** dans `Contrôles/Form 1/` : parties 1 et 2 du cours. Proposition : racines et tableau de signes d'une forme factorisée ; retrouver $a$ sur une courbe ; axe, sommet et variations.
- [ ] **Sommatif court A/B (35 min, jeudi 07/01)** dans `Contrôles/Sommatif/`, précédé de 15 min de retour sur les devoirs. Proposition : trois ou quatre exercices courts, sans calcul long : racines et signe d'une forme factorisée ; axe, sommet et variations ; axe d'une forme développée en résolvant $f(x) = c$ ; factoriser connaissant deux racines.

## Points de vigilance

- Jamais de discriminant ni de formule des racines : on travaille sur la forme factorisée ou sur des racines évidentes. Un solveur est admis si une équation n'a pas de racine évidente.
- L'axe de symétrie d'une forme développée se trouve en résolvant $f(x) = c$, pas avec $-\frac{b}{2a}$.
- Les tableaux de signes reprennent la méthode du chapitre 3 (signe de $ax + b$), une ligne par facteur.
- Les variations se lisent grâce à la symétrie et au signe de $a$ : la dérivation n'arrive qu'au chapitre 8.
- Choisir des contextes sanitaires et sociaux, comme le demande le niveau.
- Le manuel Lelivrescolaire 2021 traite aussi le degré 3 (retiré du programme en 2025) et résout $x^2 = d$ : ces exercices sont écartés ou adaptés (voir `Exercices/Extraction_Livrescolaire.md`).
- Le développement de $(a + b)^2$ n'est travaillé en questions flash que depuis le 30/11 : à la séance 4, privilégier encore le développement par double distributivité.
