"""API de QR Studio AI."""

import logging
import time
from collections import deque
from io import BytesIO
from threading import Lock

from fastapi import FastAPI, HTTPException
from fastapi.responses import Response

from app.schemas import QRRequest, StyleRequest
from app.services.qr import generate_qr
from app.services.style_ai import suggest_style
from app.services.verify import is_readable

app = FastAPI(title="QR Studio AI")

# Limite les appels à l'IA pour protéger le quota
MAX_AI_CALLS_PER_MINUTE = 10
recent_calls: deque[float] = deque()
lock = Lock()


def check_rate_limit() -> None:
    """Refuse la demande si trop d'appels ont eu lieu en une minute."""
    now = time.monotonic()
    with lock:
        while recent_calls and now - recent_calls[0] > 60:
            recent_calls.popleft()
        if len(recent_calls) >= MAX_AI_CALLS_PER_MINUTE:
            raise HTTPException(status_code=429, detail="Trop de demandes.")
        recent_calls.append(now)


def build_png(
    data: str, fill_color: str, back_color: str, style_status: str = "ok"
) -> Response:
    """Génère un QR code lisible et le renvoie en PNG."""
    image = generate_qr(data, fill_color, back_color)

    # Repli en noir et blanc si les couleurs rendent le code illisible
    if not is_readable(image, data):
        image = generate_qr(data)
        style_status = "fallback"

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return Response(
        content=buffer.getvalue(),
        media_type="image/png",
        headers={"X-Style-Status": style_status},
    )


@app.post("/qr", response_class=Response)
def create_qr(request: QRRequest) -> Response:
    """QR code avec des couleurs choisies à la main."""
    return build_png(request.data, request.fill_color, request.back_color)


@app.post("/qr/style", response_class=Response)
def create_styled_qr(request: StyleRequest) -> Response:
    """QR code avec des couleurs choisies par l'IA."""
    check_rate_limit()

    try:
        style = suggest_style(request.description)
    except Exception:
        logging.exception("Impossible d'obtenir un style de l'IA")
        return build_png(request.data, "#000000", "#ffffff", "fallback")

    return build_png(request.data, style.fill_color, style.back_color)