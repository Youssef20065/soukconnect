
from decimal import Decimal

import pytest

from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant


def test_un_panier_neuf_est_vide(nouveau_panier):
    assert nouveau_panier.est_vide()
    assert nouveau_panier.sous_total() == Decimal("0")


def test_ajouter_un_produit(nouveau_panier, huile):
    nouveau_panier.ajouter(huile, 2)
    assert nouveau_panier.nombre_articles() == 2
    assert nouveau_panier.sous_total() == Decimal("299.80")


def test_ajouter_deux_fois_le_meme_produit_cumule_la_quantite(nouveau_panier, huile):
    nouveau_panier.ajouter(huile, 1)
    nouveau_panier.ajouter(huile, 2)
    assert len(nouveau_panier.lignes) == 1
    assert nouveau_panier.quantite_de(huile) == 3


def test_on_ne_peut_pas_depasser_le_stock(nouveau_panier):
    from soukconnect.produit import ProduitEnStock

    produit = ProduitEnStock("ARG-250", "Huile d'argan 250 ml", Decimal("149.90"), 3)
    nouveau_panier.ajouter(produit, 2)

    with pytest.raises(StockInsuffisant):
        nouveau_panier.ajouter(produit, 2)

    assert nouveau_panier.quantite_de(produit) == 2


def test_une_quantite_nulle_est_refusee(nouveau_panier, huile):
    with pytest.raises(QuantiteInvalide):
        nouveau_panier.ajouter(huile, 0)


def test_le_panier_ne_reserve_pas_le_stock(nouveau_panier, huile):
    nouveau_panier.ajouter(huile, 4)
    assert huile.stock == 10


def test_retirer_une_partie_puis_tout(nouveau_panier, huile):
    nouveau_panier.ajouter(huile, 3)
    nouveau_panier.retirer(huile, 1)
    assert nouveau_panier.quantite_de(huile) == 2
    nouveau_panier.retirer(huile)
    assert nouveau_panier.est_vide()


def test_retirer_un_produit_absent_leve_une_erreur(nouveau_panier, huile):
    with pytest.raises(KeyError):
        nouveau_panier.retirer(huile)


def test_changer_la_quantite(nouveau_panier, tajine):
    nouveau_panier.ajouter(tajine, 1)
    nouveau_panier.changer_quantite(tajine, 4)
    assert nouveau_panier.quantite_de(tajine) == 4
    with pytest.raises(StockInsuffisant):
        nouveau_panier.changer_quantite(tajine, 6)


def test_sous_total_de_plusieurs_lignes(nouveau_panier, huile, tajine):
    nouveau_panier.ajouter(huile, 2)
    nouveau_panier.ajouter(tajine, 1)
    assert nouveau_panier.sous_total() == Decimal("519.80")
