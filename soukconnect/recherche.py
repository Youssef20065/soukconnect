"""Recherche par mots-clés avec un index inversé."""

from __future__ import annotations

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit


class IndexTexte:
    """Associe chaque mot normalisé aux SKU des produits qui le contiennent."""

    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}
        self._index: dict[str, set[str]] = {}

    def indexer(self, produit: Produit) -> None:
        """Ajoute un produit à l'index inversé."""
        self._produits[produit.sku] = produit

        texte = f"{produit.nom} {produit.sku}"
        for mot in set(mots_normalises(texte)):
            self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Retourne les produits contenant tous les mots recherchés."""
        mots = list(dict.fromkeys(mots_normalises(requete)))

        if not mots:
            return []

        ensembles = [self._index.get(mot, set()) for mot in mots]

        if not all(ensembles):
            return []

        skus = set.intersection(*ensembles)

        return sorted(
            (self._produits[sku] for sku in skus),
            key=lambda produit: produit.nom.lower(),
        )
