"""Format des données acceptées par l'API."""

from typing import Annotated

from pydantic import BaseModel, StringConstraints

# Texte non vide, limité pour que le QR code reste scannable
QRText = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=300),
]

# Couleur au format hexadécimal, par exemple #ff00aa
HexColor = Annotated[str, StringConstraints(pattern=r"^#[0-9a-fA-F]{6}$")]


class QRRequest(BaseModel):
    """Demande de génération d'un QR code."""

    data: QRText
    fill_color: HexColor = "#000000"
    back_color: HexColor = "#ffffff"


class StyleRequest(BaseModel):
    """Demande d'un QR code avec un style décrit en texte."""

    data: QRText
    description: QRText
