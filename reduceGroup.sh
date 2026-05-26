#!/bin/bash
set -e

# Function to simplify fundamental group.
fundGroup() {
    # Prepare a temporary file, and make sure that it will be automatically
    # cleaned up on exit.
    local tempGroup=$(mktemp --dry-run)
    trap 'rm -f "$tempGroup"' EXIT

    # Write the presentation of the fundamental group of the given
    # triangulation to the temporary file.
    echo "$1"
    $HOME/git/regina/build-group/python/regina-python group/write.py "$1" "$tempGroup"

    # Try to simplify the group using GAP.
    sage -python group/simplify.py "$tempGroup"
}

# Try to simplify the fundamental group of the given triangulation.
echo
echo "ORIGINAL TRIANGULATION"
echo "======================"
fundGroup "$1"

# Now randomise the given triangulation, and try again.
echo
echo "RANDOMISED TRIANGULATION"
echo "========================"
sig=$($HOME/git/regina/build-sud/python/regina-python randomisetri.py "$1" 2>&1 >/dev/null)
fundGroup "$sig"
