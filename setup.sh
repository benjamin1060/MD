!bin/bash

# On windows:
python --version
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt

docker --version
docker-compose up -d db

# On linux:
python3 --version
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

docker --version
docker-compose up -d db