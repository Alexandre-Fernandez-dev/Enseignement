# Ch5 Fonctions du second degré : ce qu'on peut reprendre du manuel Lelivrescolaire 2021

Source : Lelivrescolaire, Mathématiques 1re technologique (2021), chapitre 2 « Fonctions polynômes de degré 2 et 3 ». Les captures sont dans `../livrescolaire-2021/` (39 images, gardées en local, non versionnées). Elles couvrent le cours (parties A, B, C), les « Application et méthode » 3 et 4, puis les exercices 29 à 46, 60 à 72 et 83 à 95.
Document de travail (fichier prof) pour la fiche d'exercices du Ch5.
Les captures ne montrent pas les numéros de page. D'après les renvois « Pour s'entraîner » du manuel : ex. 29 p. 50, ex. 33 et 34 p. 51, ex. 64 p. 54.

## Le manuel n'est plus à jour avec le BO

Le manuel date de 2021 : il traite le degré 2 **et le degré 3**. Le degré 3 a été retiré du programme de première technologique lors de l'aménagement de 2025. Il ne revient qu'avec la dérivation (chapitres 8 et 10). On écarte donc :
- les équations $x^3 = d$ et $ax^3 + b = 0$ (ex. 40 q2 et q4, ex. 41 q1 et q4, ex. 84, ex. 90) ;
- les produits de trois facteurs et les fonctions de degré 3 (ex. 45, ex. 86 partie B, ex. 89, ex. 92) ;
- la propriété « factorisation d'un polynôme du second degré » formulée avec $ax^2 + bx + c = 0$ en général : la recherche systématique des racines n'est pas au programme (on part de racines évidentes ou données).

Autres écarts avec le BO ou avec nos choix :
- l'équation $x^2 = d$ (cours B, ex. 40, 41, 62 q2) relève de la Seconde et n'est pas une capacité de ce chapitre. On la contourne en **vérifiant** les solutions ou en **factorisant** ($-4x^2 + 36 = -4(x - 3)(x + 3)$) ;
- la parité (« la fonction est donc paire ») n'est pas au programme de la voie technologique ;
- le balayage en Python (ex. 95 q3) : la résolution graphique et le balayage ont été retirés du cours (choix de l'enseignant) ; Python et le tableur sont au chapitre 7.

## Ce que le manuel apporte, par partie de notre cours

Classement fait sur le premier plan du cours (5 parties) ; le cours a depuis été réorganisé en 3 parties. La répartition actuelle des exercices est dans `1ST2S_Ch5_Exos_Sources.md` et dans `../1ST2S_Ch5_Sequence.md`.

### 1. Forme factorisée, racines, signe (séances 1 et 2)
- **42** : $-3(x - 1)(x + 2) = 0$, application directe de la règle du produit nul. Avec **66 q1** ($2(x - 4)(x + 6)$) et **34 q1** ($2(x + 1)(x - 3)$) : série de racines à lire.
- **93 (EC T1CMATH03607) q1 à q3** : parmi $1$, $2$, $-3$, lesquelles sont des racines de $x^2 + 2x - 3$ ? Puis « montrer que $f(x) = (x - 1)(x + 3)$ » et signe. Format des épreuves communes, à reprendre tel quel.
- **43** : tableau de signes de $2(x + 1)(x + 4)$.
- **44** : $h(x) = -3(x - 1)(x - 3)$, résoudre $h(x) < 0$ (lien tableau de signes, inéquation).
- **Propriété de signe du manuel** : tableau « signe de $a$ | 0 | signe de $-a$ | 0 | signe de $a$ ». Plus visuel que notre phrase.

### 2. Allure, axe, sommet, variations (séance 3)
- **34** : $2(x + 1)(x - 3)$ : racines, axe, minimum ou maximum, valeur. Étude complète courte, à reprendre.
- **66** : $2(x - 4)(x + 6)$ : solutions de $f(x) = 0$, sommet, signe, tracé.
- **65** : tracer l'allure de $-(x + 1)(x - 5)$.
- **31** : $-\frac13(x + 4)(x - 2)$ : axe $x = -1$, $f(0)$, $f(-1)$, allure. Coefficient fractionnaire : en réserve.
- **32** et **63** : retrouver $x_1$, $x_2$ et $a$ sur une courbe (comme dans l'activité du dauphin). À refaire avec une courbe à valeurs entières.
- **30** : variations de $(2x - 1)(2x + 1)$ et $-3(x + 1)(x - 1)$ : la première n'est pas sous la forme $a(x - x_1)(x - x_2)$, à écarter.

### 3. Forme développée (séance 4)
- **38** : montrer que $2t^2 - 4t - 6 = 2(t + 1)(t - 3)$ : type de question très fréquent au bac (« montrer que »), on développe le membre de droite.
- **70** (d'après bac STMG 2014) : $C(t) = -8t^2 + 232t - 1\,232$, montrer que $C(t) = -8(t - 7)(t - 22)$, heure d'affluence maximale, nombre de visiteurs. Problème complet ; contexte à adapter (centre de vaccination).
- **87** (tennis) : $f(x) = -0{,}05x^2 + 0{,}4x + 1{,}65$ ; $f(11) = 0$, $-3$ racine, forme factorisée, axe par le calcul, puis $f(x) = 1{,}65$ par symétrie. C'est exactement la méthode du BO (axe en résolvant $f(x) = c$). Bonne synthèse.
- **94 (EC T1CMATH03542)** : $r(x) = -0{,}5x^2 + 55x$ et un tableau de valeurs : racines $0$ et $110$, forme factorisée, sommet, variations. En réserve.

### 4. Fonctions $x \mapsto ax^2$ et $x \mapsto ax^2 + c$ (séance 5)
- **29** : tableaux de variations de $-2x^2 + 1$, $3x^2 + 2$, $5 - 4x^2$. Rapide, en classe.
- **60** : associer $x^2 + 1$, $\frac{x^2}{9}$, $-\frac{x^2}{5} - 2$, $\frac{x^2}{3}$ à quatre courbes d'un même repère. On peut départager $\frac{x^2}{9}$ et $\frac{x^2}{3}$ en calculant l'image de $3$.
- **33** : associer quatre courbes (expressions non visibles sur la capture) : remplacé par le 60.
- **Application et méthode 3** et **61** : lire $f(0) = c$ et $f(1)$ sur la courbe de $ax^2 + c$, en déduire $a$. À reprendre.
- **62** : $f(x) = -4x^2 + 36$ : résoudre graphiquement puis par le calcul $f(x) = 0$ et $f(x) = 20$. On remplace « par le calcul » par une vérification et une factorisation (pas de $x^2 = d$).
- **85** : chute d'un objet, $h(t) = -\frac12 g t^2 + 30$ : demande des racines carrées approchées. En réserve.

### 5. Factoriser connaissant une racine (séance 6)
- **35** : $2x^2 + 6x - 20$ : calculer $f(-5)$, $f(-1)$, $f(1)$, $f(2)$, en déduire la factorisation.
- **64** : $4x^2 + 8x - 60$ : $3$ est racine, $f(-5)$, forme factorisée, signe, $f(x) \leqslant 0$. Complet et progressif.
- **37** : $2t^2 - 16t + 24$ : $2$ est racine ; avec l'axe $t = 4$, la deuxième racine est $6$. Joli lien entre symétrie et racines.
- **36** : $3x^2 - 2x - 1$, racines $1$ et $-\frac13$ : fraction, en réserve.
- **72** (exercice inversé) : retrouver $B(x)$ à partir d'un tableau de signes, puis avec $B(0) = 10$. Pour aller plus loin.
- **Application et méthode 4** : $3x^2 - 9x + 6$, $f(1) = f(2) = 0$, forme factorisée, signe, sommet. Exemple de synthèse modèle.

### 6. Problèmes en contexte (séance 7)
- **70** (affluence, voir partie 3) et **87** (tennis) : retenus.
- **83** : coût $f(x) = x^2 - 40x + 480$, recette $12x$, bénéfice $-(x - 40)(x - 12)$. Long (deux parties, lecture graphique). En réserve.
- **Exercice corrigé (EC T1CMATH03543)** : bénéfice $(3 - x)(x - 12)$, tableau de signes. Le corrigé du manuel donne un modèle de rédaction. En réserve.
- **86 partie A** (bac ST2S 2013, concentration d'un médicament) : lecture graphique sur une courbe qui n'est pas une parabole (degré 3). Contexte ST2S intéressant, mais hors chapitre.

## Mis de côté

| Exercice | Raison |
|---|---|
| 40, 41, 84, 90 | équations de degré 3 ($x^3 = d$) : hors programme |
| 45, 86 B, 89, 92 | fonctions de degré 3 : hors programme |
| 46 | $(x + 4)^2$ : racine double, cas non traité dans le cours |
| 67, 68, 69 | grandeurs composées ($\frac{I}{d^2}$, IMC, $\frac12 mv^2$) : intéressant pour le commentaire du BO, mais pas une étude de parabole |
| 71 | expression à reconstruire avec $f(x) = 4$ : demande $a$ fractionnaire, peu utile |
| 88 | parabole et multiplication : curiosité, demande l'équation d'une droite (chapitre 3) |
| 95 q3 | balayage en Python : retiré du chapitre |
