"""Génération de QR codes."""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# Taille en pixels d'un petit carré du QR code
BOX_SIZE = 10
# Marge autour du code, en nombre de carrés
BORDER_SIZE = 4


def generate_qr(data: str, fill_color: str = "black", back_color: str = "white"):
    """Retourne l'image d'un QR code contenant le texte donné.

    Args:
        data: texte ou lien à encoder.
        fill_color: couleur des carrés.
        back_color: couleur du fond.

    Raises:
        ValueError: si le texte est vide.
    """
    # Refuse un texte vide ou composé uniquement d'espaces
    if not data.strip():
        raise ValueError("Le texte du QR code est vide.")

    # Correction d'erreurs maximale : lisible même un peu abîmé
    qr = qrcode.QRCode(
        error_correction=ERROR_CORRECT_H,
        box_size=BOX_SIZE,
        border=BORDER_SIZE,
    )

    # Ajoute le texte et choisit la taille de grille adaptée
    qr.add_data(data)
    qr.make(fit=True)

    return qr.make_image(fill_color=fill_color, back_color=back_color)