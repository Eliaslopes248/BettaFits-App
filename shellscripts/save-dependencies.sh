#!/bin/bash

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# save all depencies from local venv in ../dependencies/requirements.txt
echo "Freezing dependencies from local venv"

pip3 freeze -l > ../dependencies/requirements.txt

echo "Freeze completed!"