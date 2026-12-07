# Ch4 : contrôle formatif court (lundi 04/01/2027) — ébauche

Fichier prof, à relire avant de passer au `.tex`.
- À produire : `2nde_Ch4_Form1_SujetA.tex`, `2nde_Ch4_Form1_SujetB.tex` et `2nde_Ch4_Form1_Corrige.tex`, plus un `def.tex` dans ce dossier (`\def \Document {Formatif 1}`).
- Préambule à copier sur `Ch 1 - Vecteurs partie 1/Contrôles/Form 2/` (sujets A/B).

## Cadre

- Durée : **12 à 15 min** (10 min sans l'exercice 3), en début de séance (lundi 04/01, rentrée des vacances de Noël), à la place des questions flash, avant l'activité sur le produit par un réel.
- Révision du 06/12 : décalé du vendredi 11/12 au jeudi 17/12. Le cours du 04/12 a été annulé : le 11/12, la distance n'aurait été vue que la veille (cours 3 le jeudi 10/12), et le cours 4 (milieu), qui part de zéro, avait besoin de ces 10 min. Le milieu, vu le 11/12, peut maintenant être évalué : exercice 3 proposé ci-dessous (on peut le retirer).
- Révision du 07/12 (pas de cours le lundi 07/12) : décalé au lundi 04/01. Révision du 07/12 (2) : le milieu est vu le vendredi 11/12, la distance le jeudi 17/12, le produit par un réel le 18/12 ; le formatif est suivi du bilan et du début de « Variations et signes » ; les ex. 8 et 14 (corrigés donnés) servent de révision pendant les vacances. Contenu inchangé ; l'exercice 3 (milieu) est à garder : le formatif a lieu après le cours 4.
- Ce qui est évalué :
  - lecture graphique des coordonnées d'un vecteur ;
  - coordonnées de $\overrightarrow{AB}$ par le calcul ;
  - une distance avec une racine à simplifier ;
  - les coordonnées d'un milieu (exercice 3, proposé).
- Notions vues du 03/12 au 18/12 : cours 1 à 6, ex. 1 à 13 de la feuille, séance différenciée du 14/12. La somme (cours 5, 14/12) et le produit par un réel (cours 6, 18/12) ne sont pas évalués.
- Sujets A et B : même structure, même difficulté, valeurs différentes. Une demi-page chacun, avec un petit repère quadrillé.
- Barème sur 5. Pas de calculatrice (ne pas l'écrire).

## Énoncé (structure commune)

En-tête habituel, puis la ligne « Nom et prénom ». Le plan est muni d'un repère orthonormé.

**Exercice 1 (2 points)**
Lire les coordonnées des vecteurs $\vec u$ et $\vec v$ représentés ci-contre.

**Exercice 2 (3 points)**
On considère les points $A$ et $B$ (coordonnées ci-dessous).
1. Calculer les coordonnées du vecteur $\overrightarrow{AB}$.
2. Calculer la longueur $AB$. Donner le résultat sous la forme $a\sqrt b$, avec $b$ entier le plus petit possible.

**Exercice 3 (1 point, proposé le 06/12)**
On considère les points $C$ et $D$ (coordonnées ci-dessous). Calculer les coordonnées du milieu $I$ du segment $[CD]$.

## Valeurs

| | Sujet A | Sujet B |
|---|---|---|
| $\vec u$ (tracé de… à…) | $(3~;~-2)$ : de $(-4~;~2)$ à $(-1~;~0)$ | $(-4~;~1)$ : de $(1~;~3)$ à $(-3~;~4)$ |
| $\vec v$ (tracé de… à…) | $(-1~;~4)$ : de $(2~;~-3)$ à $(1~;~1)$ | $(2~;~-3)$ : de $(-4~;~-1)$ à $(-2~;~-4)$ |
| Points | $A(-2~;~3)$, $B(1~;~-3)$ | $A(3~;~-1)$, $B(-1~;~-3)$ |
| $\overrightarrow{AB}$ | $\begin{pmatrix}1-(-2)\\-3-3\end{pmatrix} = \begin{pmatrix}3\\-6\end{pmatrix}$ | $\begin{pmatrix}-1-3\\-3-(-1)\end{pmatrix} = \begin{pmatrix}-4\\-2\end{pmatrix}$ |
| $AB$ | $\sqrt{3^2+(-6)^2} = \sqrt{45} = 3\sqrt5$ | $\sqrt{(-4)^2+(-2)^2} = \sqrt{20} = 2\sqrt5$ |
| Ex. 3 : $C$, $D$ | $C(-3~;~4)$, $D(5~;~-2)$ | $C(4~;~-5)$, $D(-2~;~3)$ |
| Milieu $I$ | $\left(\frac{-3+5}{2}~;~\frac{4+(-2)}{2}\right) = (1~;~1)$ | $\left(\frac{4+(-2)}{2}~;~\frac{-5+3}{2}\right) = (1~;~-1)$ |

Dans les deux sujets, les deux vecteurs ont une coordonnée négative. $\overrightarrow{AB}$ demande de soustraire un négatif, et la racine se simplifie avec $\sqrt5$.

Repère : quadrillage de $-5$ à $5$ en abscisse et de $-5$ à $5$ en ordonnée, unité $0{,}5$ cm, avec $O$, $\vec\imath$ et $\vec\jmath$ marqués.

## Barème (sur 6 avec l'exercice 3, sur 5 sans)

- Ex. 1 : 0,5 par coordonnée (2 points).
- Ex. 2 q1 : 1,5 point (0,5 pour la formule $x_B - x_A$ écrite ou utilisée, 0,5 par coordonnée juste).
- Ex. 2 q2 : 1,5 point (0,5 pour la formule de la distance, 0,5 pour $\sqrt{45}$ ou $\sqrt{20}$, 0,5 pour la simplification).
- Si $\overrightarrow{AB}$ est faux mais que la distance est bien calculée à partir de ce résultat, mettre les points de la q2.
- Ex. 3 : 0,5 par coordonnée du milieu.

## Erreurs à surveiller (pour la correction en classe)

- Sens de lecture d'un vecteur, de l'origine vers l'extrémité ; signe des coordonnées.
- $x_A - x_B$ au lieu de $x_B - x_A$.
- Parenthèses autour des négatifs : $(-6)^2 = 36$, et non $-36$.
- $\sqrt{45}$ non simplifié, ou « $\sqrt{9+36} = 3 + 6$ ».
- Milieu : différence au lieu de somme ($\frac{x_D - x_C}{2}$), ou oubli de la division par 2.

## Correction (décision du 01/12)

- **Ramassé et noté.** À corriger le lundi 04/01 au soir ; copies rendues le jeudi 07/01 (10 à 15 min de remédiation en début de séance de « Variations et signes »). Révision du 07/12 : avant, corrigé le 17/12 et rendu le 18/12.
- Correction rapide en classe, le 07/01, à partir des erreurs relevées : c'est la première partie de la séance de remédiation.
