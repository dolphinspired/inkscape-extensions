#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXTENSIONS_DIR="$SCRIPT_DIR/extensions"
INKSCAPE_EXT_DIR="$(cygpath "$APPDATA")/inkscape/extensions"

if [ ! -d "$INKSCAPE_EXT_DIR" ]; then
    echo "Inkscape extensions directory not found at path: $INKSCAPE_EXT_DIR"
    echo "Please ensure Inkscape is installed and run this script again."
    exit 1
fi

# Iterate over directories in the extensions folder
for ext_folder in "$EXTENSIONS_DIR"/*; do
    [ -d "$ext_folder" ] || continue
    echo "Processing extension folder: $ext_folder"

    ext_name=$(basename "$ext_folder")
    target_link="$INKSCAPE_EXT_DIR/$ext_name"

    # Create the target link if it does not exist.
    # Replace the target link if it already exists.
    rm -f "$target_link"
    ln -s "$ext_folder" "$target_link"
    echo "Linked: $target_link -> $ext_folder"
done

echo "Extension symlinks updated."
