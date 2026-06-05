# tests/test_cli.py
from unittest.mock import patch
from datetime import datetime
import pytest
from ton_module import generate_menu  # remplace par la fonction réelle qui génère le menu

# Plats fixes pour tous les tests
FIXED_MENU = [
    "Croissant de la mer",
    "Galette de légumes",
    "Rochers aux coco",
    "Blésotto de poireaux-jambon au Cookéo",
    "Galettes des rois",
]

# Date de départ fixe pour tous les tests
FIXED_DATE = datetime(2022, 6, 15)

@pytest.mark.parametrize("args", [
    ("full arguments",),
    ("short arguments",),
    ("only required argument",),
])
def test_cli(args):
    with patch("ton_module.datetime") as mock_datetime, \
         patch("ton_module.get_available_dishes", return_value=FIXED_MENU):

        # Fixe datetime.today() à une date connue
        mock_datetime.today.return_value = FIXED_DATE
        mock_datetime.side_effect = lambda *a, **kw: datetime(*a, **kw)

        # Appel de la fonction CLI avec arguments simulés
        res = generate_menu(start_date=FIXED_DATE, days=len(FIXED_MENU))

    # Résultat attendu, correspond aux FIXED_MENU
    expected = "\n".join([
        f"Wednesday 15 June 2022: Croissant de la mer",
        f"Thursday 16 June 2022: Galette de légumes",
        f"Friday 17 June 2022: Rochers aux coco",
        f"Saturday 18 June 2022: Blésotto de poireaux-jambon au Cookéo",
        f"Sunday 19 June 2022: Galettes des rois",
    ]) + "\n"

    assert res == expected
