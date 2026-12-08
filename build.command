#!/bin/bash
cd "$(dirname "$0")"
python3 build.py && open index.html
echo
read -n 1 -s -r -p "Press any key to close this window."
