"""Tests de la génération et de la vérification des QR codes."""

import pytest

from app.services.qr import generate_qr
from app.services.verify import is_readable

URL = "https://github.com"


# Cas normal : le QR code doit être lisible
def test_qr_noir_sur_blanc_est_lisible():
    assert is_readable(generate_qr(URL), URL)


# Cas piège : sans contraste, la lecture doit échouer
def test_qr_blanc_sur_blanc_est_illisible():
    image = generate_qr(URL, fill_color="white", back_color="white")
    assert not is_readable(image, URL)


# Une saisie vide doit être refusée
def test_texte_vide_est_refuse():
    with pytest.raises(ValueError):
        generate_qr("   ")