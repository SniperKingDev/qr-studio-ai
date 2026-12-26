"""Choix des couleurs d'un QR code par une IA."""

from google import genai
from google.genai import types
from pydantic import BaseModel

from app.config import LLM_API_KEY
from app.schemas import HexColor

MODEL = "gemini-3.5-flash-lite"

# Consignes données à l'IA
INSTRUCTIONS = (
    "Choisis les couleurs d'un QR code selon le style demandé. "
    "fill_color (les carrés) doit toujours être foncé et "
    "back_color (le fond) clair, avec un fort contraste. "
    "Si la couleur demandée est foncée (bleu, vert, rouge, violet), "
    "utilise-la pour fill_color. Si elle est claire (jaune, rose "
    "pâle, bleu ciel), utilise-la pour back_color et choisis "
    "un fill_color très foncé assorti."
)

class Style(BaseModel):
    """Couleurs proposées par l'IA."""

    fill_color: HexColor
    back_color: HexColor


def suggest_style(description: str) -> Style:
    """Demande à l'IA des couleurs correspondant à la description."""
    client = genai.Client(
        api_key=LLM_API_KEY,
        # Abandonne après 15 secondes (valeur en millisecondes)
        http_options=types.HttpOptions(timeout=15_000),
    )

    # La réponse doit être en JSON et respecter notre format
    config = types.GenerateContentConfig(
        system_instruction=INSTRUCTIONS,
        response_mime_type="application/json",
        response_json_schema=Style.model_json_schema(),
    )
    response = client.models.generate_content(
        model=MODEL, contents=description, config=config
    )

    # Ne jamais faire confiance à la réponse : on la valide
    return Style.model_validate_json(response.text)
#projet fais à 14ans avec claude AI
#26/12/2026
