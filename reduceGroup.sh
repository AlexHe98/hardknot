#!/bin/bash
set -e

# Prepare temporary files, and make sure that they will be automatically
# cleaned up on exit.
tempGroup=$(mktemp --dry-run)
trap 'rm -f "$tempGroup"' EXIT

# Randomise the given triangulation.
sig=$($HOME/git/regina/build-sud/python/regina-python randomisetri.py "$1" 2>&1 >/dev/null)
echo "$sig"

# Write the presentation of the fundamental group given by the randomised
# triangulation to the temporary file.
$HOME/git/regina/build-group/python/regina-python group/write.py "$sig" "$tempGroup"

# Try to simplify the group using GAP.
sage -python group/simplify.py "$tempGroup"
