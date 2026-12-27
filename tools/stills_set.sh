#!/usr/bin/env bash
# The pictures made ahead (ytauto/premake.py) also travel as an artifact. GitHub's cache holds 10 GB and throws the oldest sets away: on 27 Dec 2026 one
# render's 6 GB package pushed out the 168 finished pictures of two waiting videos. Artifacts stay until their date.
#   bash tools/stills_set.sh get    adds the pictures of the 3 newest sets to cache/scenes, never replaces one, never fails the job
#   bash tools/stills_set.sh pack   writes stills-set.tar (keeps the dates, premake.tidy needs them)
set -u
D=cache/scenes; mkdir -p "$D"
if [ "${1:-}" = pack ]; then
  tar -cf stills-set.tar -C "$D" .
  exit
fi
gh api "repos/$GITHUB_REPOSITORY/actions/artifacts?name=stills-set&per_page=3" -q '.artifacts[]|select(.expired|not)|.id' > ids.tmp || true
while read -r id; do
  T=$(mktemp -d)
  gh api "repos/$GITHUB_REPOSITORY/actions/artifacts/$id/zip" > "$T/a.zip" && unzip -q "$T/a.zip" -d "$T" && tar --skip-old-files -xf "$T/stills-set.tar" -C "$D" || echo "::warning::picture set $id could not be read"
  rm -rf "$T"
done < ids.tmp
rm -f ids.tmp
echo "[stills] $(find "$D" -type f | wc -l) files in the picture folder"
