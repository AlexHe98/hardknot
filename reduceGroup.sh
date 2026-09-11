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

# Function to print usage notes.
usage() {
    echo "Usage: $0 [-r]" 1>&2
    echo "  -r      Randomise triangulation (flag)"
    exit 1
}

# Should we use the original triangulation, or randomise?
RANDOMISE=false
while getopts "r" opt; do
    case ${opt} in
        r )
            RANDOMISE=true
            ;;
        \? )
            echo "Error: Invalid option -$OPTARG" 1>&2
            usage
            ;;
    esac
done

# Handle end of options.
shift $((OPTIND - 1))

# Try to simplify the fundamental group.
echo
if $RANDOMISE; then
    echo "RANDOMISED TRIANGULATION"
    echo "========================"
    sig=$($HOME/git/regina/mybuild/python/regina-python randomise/tri.py "$1" 2>&1 >/dev/null)
else
    echo "ORIGINAL TRIANGULATION"
    echo "======================"
    sig=$1
fi
fundGroup "$sig"
