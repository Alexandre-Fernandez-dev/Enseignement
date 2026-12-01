# Fiche calcul 7 — séance différenciée (lundi 07/12, demi-groupes)

Note de passation d'une conversation claude.ai (projet « Cours 2026-2027 ») vers la session VS Code.

## À faire dans la session VS Code

1. Ranger `2nde_FicheCalcul7.tex` dans `2026-2027/Secondes/Fiches calcul/Fiche calcul 7/`.
2. Compiler avec `./compile.sh` : on obtient la version prof (coups de pouce + corrigé) et la version `_ELEVE`. Le fichier n'a **jamais été compilé** (paquets `multido` et `simplekv` absents de l'environnement cloud) : vérifier l'absence d'erreurs et relire le rendu, en particulier la figure TikZ de l'ex. 4 (minipage à côté du texte) et les vecteurs-colonnes à fractions du corrigé (version C).
3. Reporter la séance dans `2nde_Ch4_Sequence.md`, `progression.md` et `progression.xlsx` (le Drive indique déjà « Vecteurs différentiés » au 07/12), puis relancer `scripts/textes_projet.py`.
4. Ne pas committer sans demande.

## Contexte et décisions

- Séance pour le travail INSPE sur la différenciation. Elle **suit directement** le cours 3 du lundi en classe entière (norme, distance, nature d'un triangle). Le milieu n'est vu que le jeudi (cours 4) : la séance l'introduit par la moyenne, sans formule exigée.
- Retour du formateur INSPE : les « chemins de réussite » sont trop longs pour une séance, et il n'est pas réaliste de donner plus d'exercices aux élèves les plus faibles.
- Choix retenus : **pas de groupes de niveau** ; les élèves **choisissent leur version** (ils peuvent en changer), avec une **table d'appui** (coups de pouce + corrigés) ; le professeur corrige les exercices clés au tableau. On différencie surtout par les **nombres** (entiers, négatifs, fractions) : même objectif, même nombre de questions pour tous.

## Contenu de la fiche (environ 50 min)

| Temps | Contenu |
|---|---|
| 0-8 | Ex. 1 commun : A(1;5), B(−1;1), C(3;4). AB = 2√5, AC = √5, BC = 5, donc rectangle en A |
| 8-30 | Ex. 2 au choix, triangle rectangle isocèle en B dans les trois versions : A (entiers, guidée, avec les carrés), B (négatifs), C (fractions, sans guidage) |
| 30-35 | Correction de l'exercice clé au tableau (version B) |
| 35-45 | Ex. 4 sur le milieu, en trois versions, sur le triangle de l'ex. 1 : M(1;2,5), MA = MB = MC = 2,5. A : M donné ; B : placer M ; C : trouver le point équidistant |
| 45-50 | Encadré « À retenir » (milieu = moyenne des coordonnées) |

Ex. 3 (pour les rapides, hors parcours) : RIEN, un rectangle (repris de l'ex. 82 p. 164 de Sésamath), avec en défi BANE, un carré (repris de l'ex. 83). Tous les calculs ont été vérifiés à la main.

## Pistes non retenues ou à revoir

- Exercices de Sésamath qui utilisent le milieu, à garder pour la fiche « Calculs en repère » du 14/12 : 172 p. 173 et 143 p. 169 (mêmes points que l'ex. 74 p. 164).
- Le support de l'« étape 0 » (triangle isocèle, réciproque de Pythagore) est en partie couvert par les coups de pouce 3 et 4. À revoir si besoin.
