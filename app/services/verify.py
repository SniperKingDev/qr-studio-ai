"""Vérification de la lisibilité d'un QR code."""

import zxingcpp


def is_readable(image, expected_data: str) -> bool:
    """Indique si l'image se décode bien vers le texte attendu."""
    # Convertit l'image du QR code en image classique (Pillow)
    picture = image.get_image().convert("RGB")

    # Cherche un code dans l'image (None si rien n'est trouvé)
    result = zxingcpp.read_barcode(picture)

    # Le code doit être détecté ET contenir le bon texte
    return result is not None and result.text == expected_data