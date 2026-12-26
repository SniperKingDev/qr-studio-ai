"""API de QR Studio AI."""

import logging
from io import BytesIO

from fastapi import FastAPI
from fastapi.responses import Response

from app.schemas import QRRequest, StyleRequest
from app.services.qr import generate_qr
from app.services.style_ai import suggest_style
from app.services.verify import is_readable

app = FastAPI(title="QR Studio AI")


def build_png(data: str, fill_color: str, back_color: str) -> Response:
    """Génère un QR code lisible et le renvoie en PNG."""
    image = generate_qr(data, fill_color, back_color)

    # Repli en noir et blanc si les couleurs rendent le code illisible
    if not is_readable(image, data):
        image = generate_qr(data)

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return Response(content=buffer.getvalue(), media_type="image/png")


@app.post("/qr", response_class=Response)
def create_qr(request: QRRequest) -> Response:
    """QR code avec des couleurs choisies à la main."""
    return build_png(request.data, request.fill_color, request.back_color)


@app.post("/qr/style", response_class=Response)
def create_styled_qr(request: StyleRequest) -> Response:
    """QR code avec des couleurs choisies par l'IA."""
    fill_color, back_color = "#000000", "#ffffff"

    try:
        style = suggest_style(request.description)
        fill_color, back_color = style.fill_color, style.back_color
    except Exception:
        # L'IA peut être indisponible : on garde le noir et blanc
        logging.exception("Impossible d'obtenir un style de l'IA")

    return build_png(request.data, fill_color, back_color)