"""API de QR Studio AI."""

from io import BytesIO

from fastapi import FastAPI
from fastapi.responses import Response

from app.schemas import QRRequest
from app.services.qr import generate_qr
from app.services.verify import is_readable

app = FastAPI(title="QR Studio AI")


@app.post("/qr", response_class=Response)
def create_qr(request: QRRequest) -> Response:
    """Génère un QR code lisible et le renvoie en PNG."""
    image = generate_qr(request.data, request.fill_color, request.back_color)

    # Repli en noir et blanc si les couleurs rendent le code illisible
    if not is_readable(image, request.data):
        image = generate_qr(request.data)

    # Écrit l'image en mémoire, sans créer de fichier sur le disque
    buffer = BytesIO()
    image.save(buffer, format="PNG")

    return Response(content=buffer.getvalue(), media_type="image/png")
