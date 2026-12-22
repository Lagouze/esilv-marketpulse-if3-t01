#!/bin/bash
set -e
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt