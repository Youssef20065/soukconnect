"""US-32 : alertes de stock bas avec le pattern Observer."""

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    def __init__(self, seuil: int = 5):
        if seuil < 0:
            raise ValueError("Le seuil doit être positif ou nul.")

        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit

            if not isinstance(produit, ProduitEnStock):
                continue

            if produit.stock < self.seuil:
                nom_cooperative = (
                    produit.cooperative.nom if produit.cooperative else "Sans coopérative"
                )

                alerte = Alerte(
                    cooperative=nom_cooperative,
                    sku=produit.sku,
                    stock_restant=produit.stock,
                )

                if alerte not in self.alertes:
                    self.alertes.append(alerte)
