# Génère les sujets A et B du contrôle mixte (fonctions affines et suites) de 1re ST2S :
#   1ST2S_Ch4_Sommatif_SujetA.tex et 1ST2S_Ch4_Sommatif_SujetB.tex
# Les deux sujets ont la même structure ; seules les valeurs (dictionnaires SUJETS) changent.
# Relancer depuis ce dossier :  python3 genere_sujets.py
# puis compiler :               latexmk -xelatex 1ST2S_Ch4_Sommatif_SujetA.tex (idem B)

MODELE = r"""%LTeX: language=fr-FR
% Fichier généré par genere_sujets.py (ne pas modifier à la main : modifier le script et le relancer).
% Sujet commun à toute la classe (inclusion) : une seule action par question, verbes d'action en gras, mise en page aérée.
% Barème par question : ex. 1 : 1 point par question (q3 a et b ensemble) ; ex. 2 : 1 point par question ;
% ex. 3 : q1 2 points (a 1, b 1), q2 2 points ; ex. 4 : 1 point par question ; ex. 5 : 1 point par question.
% \opt marque discrètement une question facultative pour les élèves qui ont un aménagement (calculatrice, tiers-temps) :
% ex. 1 q1 et q4, ex. 3 q1 b, ex. 4 q4, soit 4 points, à la place d'un tiers-temps (impossible sur une heure).
% La marque n'est pas expliquée dans l'énoncé ; l'élève est prévenu à l'oral ; sa note est sur 16, multipliée par 1,25.
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[french]{babel}
\usepackage[hmargin=1.6cm, vmargin=1.1cm, includeheadfoot, headheight=15pt]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{enumitem}
\usepackage{tcolorbox}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage{pifont}
\usepackage{currfile}
\usepackage{fancyhdr}
\usepackage{lastpage}

\tcbuselibrary{skins}

\definecolor{bandeau}{HTML}{E8EEF7}

% Bandeau de titre pour chaque exercice
\newtcbox{\exobox}{
  colback=bandeau, colframe=bandeau, boxrule=0pt,
  arc=0pt, left=4pt, right=4pt, top=3pt, bottom=3pt,
  fontupper=\bfseries, width=\linewidth, halign=left
}

% \exotitre{numéro}{titre}{barème} : bandeau seul (utilisable dans une minipage)
\newcommand{\exotitre}[3]{%
  \noindent\exobox{Exercice #1 --- #2 \hfill (#3 points)}\par
  \vspace{0.4em}
}
% \exercice{numéro}{titre}{barème} : espace élastique + bandeau (répartit les exercices sur la page)
\newcommand{\exercice}[3]{%
  \vspace{1em plus 1fill}
  \exotitre{#1}{#2}{#3}
}

\input{def.tex}

% En-tête et pied de page (même modèle que les fiches d'exercices de 1re ST2S)
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\Niveau}
\fancyhead[C]{Chapitres 3 et 4}
\fancyhead[R]{\Document\ (\textbf{<<S>>}) -- 55 min}
\fancyfoot[L]{A. Fernandez}
\fancyfoot[R]{\thepage\ / \pageref{LastPage}}
\setlist{topsep=4pt, itemsep=9pt, parsep=0pt}
\setlength{\parskip}{3pt}
\setlength{\parindent}{0pt}

% Question facultative pour un élève avec aménagement (marque dans la marge de droite)
\newcommand{\opt}{\hfill{\small$\circ$}}

\begin{document}

\begin{center}
  {\large\bfseries Contrôle --- Fonctions affines et suites}
\end{center}

\vspace{0.3em}
\noindent\textit{\underline{Calculatrice non autorisée.} La qualité de la rédaction et la justification des réponses seront prises en compte dans la notation. Détailler les calculs.}

% ================= Automatismes =================
% Page 1 : deux exercices seulement, questions plus espacées
\begingroup
\setlist{topsep=6pt, itemsep=14pt, parsep=0pt}
\vspace{1.5em}
\exotitre{1}{Automatismes}{4}
Les questions sont indépendantes.
\begin{enumerate}
  \item \textbf{Calculer} $<<RAC>>$.\opt
  \item \textbf{Résoudre} l'équation $<<EQ>>$.
  \item Un article coûte $<<PRIX>>$~euros.
  \begin{enumerate}[label=\alph*)]
    \item Son prix augmente de $<<T>>\,\%$. \textbf{Calculer} le nouveau prix.
    \item Ensuite, ce nouveau prix baisse de $<<T>>\,\%$. \textbf{Calculer} le prix final.
  \end{enumerate}
  \item \textbf{Factoriser} le plus possible $<<FACT>>$.\opt
\end{enumerate}

% ================= Fonctions affines =================
\exercice{2}{Fonction affine}{5}
Soit $<<F>>$ la fonction définie sur $\mathbb{R}$ par $<<F>>(x) = <<EXPR>>$.
\begin{enumerate}
  \item \textbf{Donner} le coefficient directeur de la droite qui représente $<<F>>$.
  \item \textbf{Donner} l'ordonnée à l'origine de cette droite.
  \item \textbf{Donner} le sens de variation de $<<F>>$ sur $\mathbb{R}$. Justifier avec la question 1.
  \item \textbf{Déterminer}, par le calcul, l'antécédent de $<<ANT>>$ par $<<F>>$.
  \item \textbf{Dresser} le tableau de signes de la fonction $<<F>>$ sur $\mathbb{R}$.
\end{enumerate}
\endgroup

\vspace{1em plus 1.5fill}
\noindent\hfill\textbf{Tournez la page}\enspace{\Large\ding{228}}

% ================= Droites =================
\newpage
\exotitre{3}{Droites}{4}
\begin{enumerate}
  \item On donne les points $A<<PA>>$ et $B<<PB>>$.
  \begin{enumerate}[label=\alph*)]
    \item \textbf{Calculer} le coefficient directeur de la droite $(AB)$.
    \item \textbf{Déterminer} l'équation réduite de la droite $(AB)$.\opt
  \end{enumerate}
\end{enumerate}
\noindent\begin{minipage}[t]{0.55\linewidth}
\vspace{0pt}
\begin{enumerate}[start=2]
  \item On a tracé ci-contre la droite $d$.
  \begin{enumerate}[label=\alph*)]
    \item \textbf{Lire} le coefficient directeur de $d$.
    \item \textbf{Lire} l'ordonnée à l'origine de $d$.
    \item \textbf{Donner} l'équation réduite de $d$.
  \end{enumerate}
\end{enumerate}
\end{minipage}
\hfill
\begin{minipage}[t]{0.42\linewidth}
\vspace{0pt}
\centering
\begin{tikzpicture}[x=0.62cm, y=0.62cm]
  \draw[gray!40, very thin, step=1] (-2,-2) grid (7,5);
  \draw[->, thick] (-2,0) -- (7.5,0) node[below right] {\small $x$};
  \draw[->, thick] (0,-2) -- (0,5.5) node[above left] {\small $y$};
  \foreach \x in {-2,-1,1,2,...,7} \node[below, font=\scriptsize] at (\x,0) {$\x$};
  \foreach \y in {-2,-1,1,2,...,5} \node[left, font=\scriptsize] at (0,\y) {$\y$};
  \node[below left, font=\scriptsize] at (0,0) {$0$};
  \draw[very thick, blue!70!black, domain=-2:7] plot (\x,{-0.5*\x+<<P>>});
  \node[above right] at (1,<<PLAB>>) {$d$};
\end{tikzpicture}
\end{minipage}

% ================= Suites =================
\exercice{4}{Une suite en contexte}{4}
<<CTX1>>\\
<<CTX2>>
\begin{enumerate}
  \item \textbf{Calculer} $<<U>>_1$ et $<<U>>_2$.
  \item \textbf{Exprimer} $<<U>>_{n+1}$ en fonction de $<<U>>_n$.
  \item On admet que $<<U>>_n = <<EXPL>>$. \textbf{Calculer} $<<U>>_{10}$.
  \item \textbf{Interpréter} ce résultat par une phrase.\opt
\end{enumerate}

\vspace{1em plus 1fill}
\noindent\begin{minipage}[t]{0.55\linewidth}
\vspace{0pt}
\exotitre{5}{Termes d'une suite}{3}
\raggedright
\begin{enumerate}
  \item La suite $v$ est définie par $v_0 = <<V0>>$ et\\ ${v_{n+1} = <<REL>>}$.\\
  \textbf{Calculer} $v_1$, $v_2$ et $v_3$.
  \item On a représenté ci-contre les premiers termes d'une suite $w$. \textbf{Lire} $w_0$ et $w_3$.
  \item \textbf{Donner} le sens de variation de la suite $w$, d'après le graphique.
\end{enumerate}
\end{minipage}
\hfill
\begin{minipage}[t]{0.42\linewidth}
\vspace{0pt}
\centering
\begin{tikzpicture}[x=0.85cm, y=0.4cm]
  \draw[gray!40, very thin, xstep=1, ystep=1] (0,0) grid (6,13);
  \draw[->, thick] (0,0) -- (6.5,0) node[below right] {\small $n$};
  \draw[->, thick] (0,0) -- (0,13.6);
  \foreach \x in {1,...,6} \node[below, font=\scriptsize] at (\x,0) {$\x$};
  \foreach \y in {2,4,...,12} \node[left, font=\scriptsize] at (0,\y) {$\y$};
  \node[below left, font=\scriptsize] at (0,0) {$0$};
  \foreach \n/\w in {<<PTS>>} \fill[red] (\n,\w) circle (3pt);
\end{tikzpicture}
\end{minipage}

\vspace*{0pt plus 1fill}
\end{document}
"""

SUJETS = {
    "A": {
        "RAC": r"\sqrt{2} \times \sqrt{18}", "EQ": "(x + 3)(2x - 8) = 0", "PRIX": "200", "T": "10",
        "FACT": "4x^2 + 12x",
        "F": "f", "EXPR": "-2x + 8", "ANT": "14",
        "PA": "(1~;~1)", "PB": "(3~;~5)", "P": "3", "PLAB": "2.5",
        "CTX1": "Un EHPAD accueille $60$ résidents en 2026. Chaque année, il accueille $4$ résidents de plus.",
        "CTX2": "On note $r_n$ le nombre de résidents en $2026 + n$. Ainsi $r_0 = 60$.",
        "U": "r", "EXPL": "60 + 4n",
        "V0": "3", "REL": r"2 \times v_n - 1", "PTS": "0/12, 1/9, 2/7, 3/6, 4/5, 5/4.5",
    },
    "B": {
        "RAC": r"\sqrt{3} \times \sqrt{27}", "EQ": "(x - 5)(3x + 6) = 0", "PRIX": "50", "T": "20",
        "FACT": "6x^2 - 15x",
        "F": "g", "EXPR": "-3x + 9", "ANT": "15",
        "PA": "(2~;~1)", "PB": "(4~;~7)", "P": "2", "PLAB": "1.5",
        "CTX1": "Une crèche accueille $45$ enfants en 2026. Chaque année, elle accueille $3$ enfants de plus.",
        "CTX2": "On note $c_n$ le nombre d'enfants en $2026 + n$. Ainsi $c_0 = 45$.",
        "U": "c", "EXPL": "45 + 3n",
        "V0": "2", "REL": r"3 \times v_n - 2", "PTS": "0/2, 1/3, 2/5, 3/8, 4/11, 5/12.5",
    },
}

for lettre, valeurs in SUJETS.items():
    texte = MODELE.replace("<<S>>", lettre)
    for cle, val in valeurs.items():
        texte = texte.replace("<<" + cle + ">>", val)
    assert "<<" not in texte, "valeur manquante"
    with open(f"1ST2S_Ch4_Sommatif_Sujet{lettre}.tex", "w", encoding="utf-8") as f:
        f.write(texte)
    print(f"1ST2S_Ch4_Sommatif_Sujet{lettre}.tex écrit")
