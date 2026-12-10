# Déroulement de la séquence — Première ST2S, Ch. 5 : Fonctions du second degré

Période : du jeudi 10/12/2026 au vendredi 08/01/2027 : 8 séances, 5 avant les vacances de Noël (la première de 35 min) et 3 après. Pas de cours le jeudi 03/12 ; le vendredi 04/12 est perdu (professeur absent). Le jeudi 10/12 commence par une correction ciblée pour le contrôle mixte (20 min), qui a lieu le vendredi 11/12 en 1re heure. Formatif de 15 min sur la partie 1 le vendredi 18/12 (1re heure) ; retour sur les devoirs et sommatif court (35 min) le jeudi 14/01.
Décalages décidés le 07/12 et le 08/12/2026 : le chapitre finit le vendredi 08/01 (2e heure comprise) et le chapitre 6 commence le vendredi 15/01.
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
| Fiche d'exercices (19 exercices, 4 pages, recto verso) | `Exercices/1ST2S_Ch5_Exos.tex` ; corrigé prof : `Exercices/Corrigés/1ST2S_Ch5_Exos_Corrige.tex` ; version à projeter, sans réponses, en paysage, un exercice par page (page N = exercice N, comme le corrigé), énoncé à gauche et moitié droite libre pour corriger : `Exercices/1ST2S_Ch5_Exos_Projection.pdf`, et un PDF par exercice, plus rapide à ouvrir sur le TNI : `Exercices/Projection/1ST2S_Ch5_Exos_Projection_Ex01.pdf`… (produits par `compile.sh`) |
| Sélection dans le manuel Lelivrescolaire 2021, sources de la feuille | `Exercices/Extraction_Livrescolaire.md`, `Exercices/1ST2S_Ch5_Exos_Sources.md` (captures dans `livrescolaire-2021/`, non versionnées) |
| Contrôle formatif A/B (15 min, vendredi 18/12) | à faire : `Contrôles/Form 1/` |
| Sommatif court A/B (35 min, jeudi 14/01) | à faire : `Contrôles/Sommatif/` |

## Questions flash de la période

| À partir du | Calcul numérique | Calcul littéral | Autre |
|---|---|---|---|
| 30/11 | Ordres de grandeur | Développer $(a+b)^2$, $(a-b)^2$ | Probabilités |
| 14/12 | Conversions | Suites | Pourcentages, coefficient multiplicateur |

Les questions flash du 02/11 (signe des fonctions affines, tableaux de signes graphiquement) et du 16/11 (équations produit nul) ont préparé ce chapitre : on s'appuie dessus dès les séances 2 et 3 (racines, signe) et à la séance 7 (factorisation). Le développement de $(a+b)^2$ devait commencer en questions flash le 30/11 et accompagner le développement (séance 5).

## Séances

Une séance d'1 h compte environ 10 min de questions flash. En classe, on garde les exercices qui installent la notion. La suite d'un exercice commencé, ou un exercice du même type, est donnée en devoir (environ 15 min de travail).

Les séances 4 et 5 (vendredi 18/12), 7 et 8 (vendredi 08/01) se suivent le même vendredi : un devoir n'est donné qu'en fin de 2e heure ou le jeudi. La séance 2 (vendredi 11/12, 2e heure) suit le contrôle mixte. Au plus deux exercices en classe par séance (l'un court ou à l'oral).

Plan du cours : une forme à la fois. On tire tout de la forme factorisée (celle de l'activité), puis on passe à la forme développée, et enfin on factorise une forme développée pour retrouver racines et signe. Les numéros d'exercices renvoient à `Exercices/1ST2S_Ch5_Exos.tex`, rangés dans le même ordre :
1. Forme factorisée : racines et signe (1.1 définitions et racines ; 1.2 retrouver $a$ à partir des racines et d'un point ; 1.3 signe) : ex. 1 à 4.
2. La parabole (2.1 allure ; 2.2 axe et sommet ; 2.3 variations) : ex. 5 et 6.
3. Forme développée (3.1 développer, montrer une égalité ; 3.2 axe en résolvant $f(x) = c$ ; 3.3 cas $b = 0$, $ax^2$ et $ax^2 + c$ ; 3.4 associer une parabole à son expression) : ex. 7 à 11.
4. Factoriser une forme développée (4.1 vérifier qu'un nombre est racine ; 4.2 factoriser : deux racines connues, une seule racine, ou par $x$ ; 4.3 signe d'une forme développée en la factorisant) : ex. 12 à 17.
5. Problèmes : ex. 18 et 19.

Exercices et questions « entraînement », prévus ni en classe ni en devoir (élèves rapides, révisions avant le contrôle de janvier) : ex. 3 q2 b, ex. 7 q3, ex. 13, ex. 15 b et d, ex. 17 ; ex. 4 pour aller plus loin.

### Séance 1 — Découverte : le saut du dauphin (jeudi 10/12, 35 min)
- Les 20 premières minutes : correction ciblée pour le contrôle mixte du lendemain (ex. 11 q1 et q3, ex. 13 du chapitre 4 ; voir la séquence du chapitre 4). Pas de questions flash.
- **Activité 1** (environ 35 min, bilan compris) : la trajectoire est modélisée par $f(t) = a(t - t_1)(t - t_2)$.
  - Questions 1 et 2 : le dauphin est au niveau de l'eau à $t = 1$ et $t = 5$, donc $f(1) = f(5) = 0$, d'où $t_1 = 1$, $t_2 = 5$ et $f(t) = a(t - 1)(t - 5)$.
  - Question 3 : $f(2) = 1{,}5$ donne $a \times 1 \times (-3) = 1{,}5$, donc $a = -0{,}5$.
  - Question 4 : tableau de valeurs ($0$ ; $1{,}5$ ; $2$ ; $1{,}5$ ; $0$ ; $f(1)$, $f(2)$ et $f(5)$ sont déjà connus ; on peut répartir $f(3)$ et $f(4)$ entre les rangées), points placés dans le repère, puis courbe projetée avec `1ST2S_Ch5_Parabole.ggb` (la liste T affiche les points du tableau) : c'est une parabole.
  - Question 5 : $f(t) = -0{,}5(t^2 - 6t + 5) = -0{,}5t^2 + 3t - 2{,}5$.
  - Bilan : forme factorisée, racines (solutions de $f(x) = 0$), forme développée ; $a$ est le même dans les deux formes. Avec GeoGebra, faire varier $x_1$ et $x_2$ (la courbe coupe l'axe des abscisses en $x_1$ et $x_2$) puis, après la question 5, cocher « Afficher la forme développée » : la formule développée s'affiche et suit les curseurs.
- Si la correction déborde, on s'arrête après la question 3 et la suite passe au vendredi 11/12 (2e heure).
- **Fait le 10/12** : activité jusqu'à la question 4 (tableau de valeurs, courbe projetée avec GeoGebra). Devoir pour le vendredi 11/12 : tracer la courbe (q4 b), développer $f(t)$ (q5), compléter les deux premiers points du bilan (parabole, racines).
- Devoir pour le vendredi 11/12 : réviser le contrôle mixte.

### Séance 2 — Définitions, racines, retrouver $a$ (vendredi 11/12, 2e heure, après le contrôle mixte)
- Pas de questions flash (les élèves sortent d'un contrôle de 55 min).
- **Fin de l'activité 1** (5 min) : correction du devoir (tracé, question 5 par double distributivité, deux premiers points du bilan), puis dernier point du bilan (forme développée, $a$ est le même dans les deux formes). GeoGebra déjà fait le 10/12.
- **Cours** : 1.1, rapidement, puisque le bilan a déjà donné les définitions (exemple du dauphin, définition, proposition sur les racines ; les exemples cherchés par les élèves).
- **En classe** : ex. 1 à l'écrit, juste après le 1.1 (application avant la suite du cours), corrigé au tableau.
- **Cours** : 1.2, rappel de la question 3 de l'activité (méthode ; l'exemple cherché par les élèves).
- **Devoir** pour le jeudi 17/12 : ex. 2 (retrouver $a$ sur une courbe), lancé en classe (q1 et q2 ensemble) s'il reste du temps.

### Séance 3 — Signe d'une forme factorisée (jeudi 17/12)
- Questions flash, 8 min ; correction de l'ex. 2, 5 min.
- **Cours** : 1.3, signe d'une forme factorisée (une ligne par facteur, comme au chapitre 3 ; proposition et tableau type).
- **En classe** : ex. 3 q1.
- **Devoir** pour le vendredi 18/12 : ex. 3 q2 a ; réviser le formatif (partie 1 du cours).

### Séance 4 — Formatif (15 min), la parabole : allure, axe, sommet, variations (vendredi 18/12, 1re heure)
- **Contrôle formatif A/B (15 min)**, à la place des questions flash : partie 1 du cours (racines d'une forme factorisée, retrouver $a$, tableau de signes).
- **Cours** : partie 2 en entier. **Démonstration GeoGebra** (`1ST2S_Ch5_Parabole.ggb`, curseur $a$) : parabole tournée vers le haut ou le bas, axe au milieu des racines, sommet ; retour au dauphin (axe $t = 3$, hauteur maximale $f(3) = 2$ m). Exemple $2(x - 1)(x - 5)$.
- **En classe** : ex. 5 (étude complète), commencé.
- Pas de devoir (la 2e heure suit).

### Séance 5 — Forme développée : développer, axe en résolvant $f(x) = c$ (vendredi 18/12, 2e heure)
- Fin et correction de l'ex. 5, 10 min.
- **Cours** : 3.1, rappel de la question 5 de l'activité (développer ; « montrer que », avec la rédaction de l'exemple) ; 3.2, $f(0) = c$ et axe en résolvant $f(x) = c$, exemple $-x^2 + 4x + 5$.
- **En classe** : ex. 7 q1 ; ex. 8 q1.
- **Devoir** pour la rentrée (vacances de Noël) : ex. 6 (étude et tracé), ex. 7 q2 (montrer que), ex. 8 q2 (axe d'une forme développée) et ex. 12 q1. L'ex. 12 q1 (parmi $1$, $2$, $-3$, lesquels sont racines de $x^2 + 2x - 3$ ?) se fait avec la définition d'une racine (partie 1.1) : il fait découvrir le 4.1. Corrigé mis en ligne pendant les vacances.

### Séance 6 — Cas $ax^2 + c$, associer une parabole (jeudi 07/01)
- Questions flash, 8 min ; questions des élèves sur les devoirs des vacances, 10 min (le corrigé est en ligne : pas de correction complète).
- **Cours** : 3.3, cas $b = 0$ (**démonstration GeoGebra** : afficher le curseur $c$ et la courbe $h$ dans la vue Algèbre), ex. 9 à l'oral pendant le cours.
- **En classe** : ex. 11 (associer quatre paraboles) ; la méthode 3.4 est écrite en bilan de l'exercice (3 min), avec l'exemple des quatre courbes du cours : une seule sous-partie de cours nouvelle au retour des vacances.
- **Devoir** pour le vendredi 08/01 : ex. 10.

### Séance 7 — Vérifier une racine, factoriser (vendredi 08/01, 1re heure)
- Correction de l'ex. 10, 5 min.
- **Cours** : 4.1 en bilan de l'ex. 12 q1 (3 min : on recopie la méthode et l'exemple, déjà compris) ; 4.2, propriété de factorisation (deux racines connues : $f(x) = a(x - x_1)(x - x_2)$, exemple $3x^2 - 9x + 6$), puis cas simples (une seule racine connue, on compare les termes constants ; ou par $x$).
- **En classe** : ex. 12 q2 ; ex. 15 a et c.
- Pas de devoir (la 2e heure suit).

### Séance 8 — Signe d'une forme développée, synthèse (vendredi 08/01, 2e heure)
- **Cours** : 4.3, signe d'une forme développée : on factorise, puis on étudie le signe de la forme factorisée (exemple $x^2 - 5x + 6$).
- **En classe** : ex. 12 q3 (court) ; ex. 16 (racine donnée, factorisation, signe, inéquation).
- **Devoir** pour le jeudi 14/01 : ex. 14 ($-4x^2 + 36$), ex. 18 (centre de vaccination) et ex. 19 (synthèse : tennis). Corrigé mis en ligne ; réviser le sommatif.

### Contrôles
- **Formatif** (15 min, sujets A et B) : vendredi 18/12, début de la séance 4, sur la partie 1 du cours. Fichiers à faire : `Contrôles/Form 1/`.
- **Sommatif court** (35 min, sujets A et B) : jeudi 14/01, sur tout le chapitre. Il est précédé d'un retour sur les devoirs (15 min : questions des élèves sur les ex. 14, 18 et 19, dont le corrigé est mis en ligne). Le chapitre 6 commence le vendredi 15/01. Fichiers à faire : `Contrôles/Sommatif/`.

## À faire (décidé le 02/12, à préparer plus tard)

- [x] **Corrigé de la fiche d'exercices** (`Exercices/Corrigés/1ST2S_Ch5_Exos_Corrige.tex`, fait le 02/12 ; au format des corrigés de Seconde depuis le 09/12 : un exercice par page, énoncé rappelé en haut et lu dans la feuille grâce aux balises `%<*exN>`, 19 pages, la page N est l'exercice N) : mettre en ligne le corrigé des ex. 6, 7, 8 et 12 q1 pendant les vacances de Noël, puis celui des ex. 14, 18 et 19 après le vendredi 08/01 (pas de correction en classe).
- [ ] **Formatif A/B (15 min, vendredi 18/12, 1re heure)** dans `Contrôles/Form 1/` : partie 1 du cours (la partie 2 n'est vue qu'après le formatif). Proposition : racines et tableau de signes d'une forme factorisée ; retrouver $a$ sur une courbe.
- [ ] **Sommatif court A/B (35 min, jeudi 14/01)** dans `Contrôles/Sommatif/`, précédé de 15 min de retour sur les devoirs. Proposition : trois ou quatre exercices courts, sans calcul long : racines et signe d'une forme factorisée ; axe, sommet et variations ; axe d'une forme développée en résolvant $f(x) = c$ ; factoriser connaissant deux racines.

## Points de vigilance

- Jamais de discriminant ni de formule des racines : on travaille sur la forme factorisée ou sur des racines évidentes. Un solveur est admis si une équation n'a pas de racine évidente.
- L'axe de symétrie d'une forme développée se trouve en résolvant $f(x) = c$, pas avec $-\frac{b}{2a}$.
- Les tableaux de signes reprennent la méthode du chapitre 3 (signe de $ax + b$), une ligne par facteur.
- Les variations se lisent grâce à la symétrie et au signe de $a$ : la dérivation n'arrive qu'au chapitre 8.
- Choisir des contextes sanitaires et sociaux, comme le demande le niveau.
- Le manuel Lelivrescolaire 2021 traite aussi le degré 3 (retiré du programme en 2025) et résout $x^2 = d$ : ces exercices sont écartés ou adaptés (voir `Exercices/Extraction_Livrescolaire.md`).
- Le développement de $(a + b)^2$ n'est travaillé en questions flash que depuis le 30/11 : à la séance 5, privilégier encore le développement par double distributivité. Les thèmes du 30/11 n'ont pas pu être travaillés (pas de cours le 03/12, absence le 04/12, contrôle le 11/12) : les reprendre en questions flash dès le 17/12.
- Séance chargée : la séance 4 (formatif, partie 2 en entier). L'ex. 5 se finit en début de 2e heure ; ne pas raccourcir le cours.
- Pas deux sous-parties de cours nouvelles au retour des vacances : le 3.4 est écrit en bilan de l'ex. 11 (séance 6), le 4.1 est découvert dans le devoir des vacances (ex. 12 q1, séance 7).
- Les décalages du 04/12 et du 10/12 laissent 5 h au chapitre 6 du 15/01 au 22/01 ; objectif : lui garder 7 h (à décider plus tard).
