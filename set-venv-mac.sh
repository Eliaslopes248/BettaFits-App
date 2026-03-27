#!/bin/bash


# to run this script and have results persist RUN:
# . ./set-venv-mac.sh
# OR
# source ./set-venv-mac.sh

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"


# create a venv if one doesnt exist already
if [ ! -d "venv" ]; then
    echo "Task: Creating virtual environment"
    # create venv
    python3 -m venv venv
fi

echo "Task: Activating virtual environment"
# activate the venv
source venv/bin/activate

# install all dependencies from requirements.txt
if [ -f "./dependencies/requirements.txt" ]; then
    echo "Task: Installing dependencies"
    pip3 install -r ./dependencies/requirements.txt

else
    # no dependencies to install
    echo "Warning: no requirements.txt"
fi
