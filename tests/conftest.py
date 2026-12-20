
from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def youssef() -> Client:
    return Client("Youssef Alaoui", "youssef@example.ma", "Casablanca")


@pytest.fixture
def huile() -> ProduitEnStock:
    return ProduitEnStock(
        "ARG-250",
        "Huile d'argan 250 ml",
        Decimal("149.90"),
        10,
    )


@pytest.fixture
def tajine() -> ProduitEnStock:
    return ProduitEnStock(
        "POT-12",
        "Tajine de Safi",
        Decimal("220.00"),
        5,
    )


@pytest.fixture
def nouveau_panier(youssef) -> Panier:
    return Panier(youssef)

@pytest.fixture
def panier_rempli(nouveau_panier, huile, tajine):
    nouveau_panier.ajouter(huile, 2)
    nouveau_panier.ajouter(tajine, 1)
    return nouveau_panier


@pytest.fixture
def commande_en_attente(panier_rempli):
    from soukconnect.commande import Commande

    return Commande.depuis_panier(panier_rempli)
