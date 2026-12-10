#!/usr/bin/env bash
# Découpe une version à projeter (fichier_Projection.pdf) en un PDF par exercice, dans le
# sous-dossier Projection/ placé à côté : fichier_Projection_Ex01.pdf, fichier_Projection_Ex02.pdf…
# (repère avec une lettre, bandeau « Exercice A1 » : fichier_Projection_ExA1.pdf)
# Un petit PDF s'ouvre plus vite qu'un long sur le tableau numérique (TNI).
# - Une page « Exercice N (suite) » reste dans le PDF de l'exercice N.
# - Le bandeau « Exercice N » ou « Exercice A1 » doit commencer la page.
# - Une page sans bandeau « Exercice N » (document qui n'est pas une feuille d'exercices)
#   donne un PDF à elle seule : fichier_Projection_P01.pdf…
# - Les anciens découpages du même fichier sont supprimés d'abord (exercice retiré = PDF retiré).
# Appelé par compile.sh ; à la main : scripts/decouper_projection.sh chemin/vers/fichier_Projection.pdf
# Dépendances : poppler (pdfinfo, pdftotext), qpdf.
set -e
pdf="$1"
dossier="$(dirname "$pdf")/Projection"
base="$(basename "$pdf" .pdf)"
pages=$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')

noms=() debuts=() fins=()
for ((p = 1; p <= pages; p++)); do
  bandeau=$(pdftotext -f "$p" -l "$p" "$pdf" - | grep -m1 -oE '^Exercice [A-Z]?[0-9]+( \(suite\))?' || true)
  if [[ $bandeau == *"(suite)" && ${#noms[@]} -gt 0 ]]; then
    fins[-1]=$p
    continue
  fi
  if [[ -n $bandeau ]]; then
    repere=${bandeau#Exercice }
    if [[ $repere =~ ^[0-9]+$ ]]; then printf -v nom 'Ex%02d' "$((10#$repere))"; else nom="Ex$repere"; fi
  else
    printf -v nom 'P%02d' "$p"
  fi
  noms+=("$nom") debuts+=("$p") fins+=("$p")
done

mkdir -p "$dossier"
rm -f "$dossier/${base}"_Ex*.pdf "$dossier/${base}"_P*.pdf
for i in "${!noms[@]}"; do
  qpdf --empty --deterministic-id --pages "$pdf" "${debuts[i]}-${fins[i]}" -- "$dossier/${base}_${noms[i]}.pdf"
done
echo "${#noms[@]} PDF dans $dossier"
