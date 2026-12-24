"""Configuration du projet, lue depuis le fichier .env."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Charge le fichier .env situé à la racine du projet
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# Clé secrète du fournisseur d'IA (chaîne vide si absente)
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
