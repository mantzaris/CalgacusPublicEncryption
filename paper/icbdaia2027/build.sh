#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

# Keep the output reproducible on the same TeX installation.
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1795305600}"
export FORCE_SOURCE_DATE=1
mkdir -p build
if ! latexmk -g -pdf -interaction=nonstopmode -halt-on-error \
    -outdir=build main.tex > build/build.log 2>&1; then
    tail -n 60 build/build.log >&2
    exit 1
fi
python3 check_submission.py

# Replace the tracked PDF only after compilation and all checks succeed.
cp build/main.pdf build/publish.pdf
mv -f build/publish.pdf main.pdf
printf 'Built main.pdf. Commit it together with any manuscript, bibliography or figure changes.\n'
