
"""Gestion des avis clients de SoukConnect."""

from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from soukconnect.exceptions import ErreurSoukConnect

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.produit import Produit


class AvisRefuseError(ErreurSoukConnect):
    """Un avis ne respecte pas les règles métier."""


@dataclass
class Avis:
    client: Client
    produit: Produit
    note: int
    commentaire: str
    signalements: set[str] = field(default_factory=set)

    @property
    def est_visible(self) -> bool:
        return len(self.signalements) < 3


class ServiceAvis:
    """Publie, signale et consulte les avis clients."""

    def __init__(self):
        self._avis: list[Avis] = []

    def publier(
        self,
        client: Client,
        produit: Produit,
        note: int,
        commentaire: str,
        commandes: list[Commande],
    ) -> Avis:
        if isinstance(note, bool) or not isinstance(note, int) or not 1 <= note <= 5:
            raise AvisRefuseError("La note doit être comprise entre 1 et 5")

        if not isinstance(commentaire, str) or len(commentaire) > 500:
            raise AvisRefuseError("Le commentaire ne doit pas dépasser 500 caractères")

        deja_achete = any(
            commande.client == client
            and commande.statut == StatutCommande.LIVREE
            and any(ligne.produit == produit for ligne in commande.lignes)
            for commande in commandes
        )

        if not deja_achete:
            raise AvisRefuseError(
                "Seul un client qui a reçu ce produit peut le noter"
            )

        deja_note = any(
            avis.client == client and avis.produit == produit
            for avis in self._avis
        )

        if deja_note:
            raise AvisRefuseError("Un seul avis par client et par produit")

        avis = Avis(client, produit, note, commentaire)
        self._avis.append(avis)
        return avis

    def signaler(self, avis: Avis, client: Client) -> None:
        if avis not in self._avis:
            raise AvisRefuseError("Cet avis n'existe pas")

        if not avis.est_visible:
            raise AvisRefuseError("Cet avis est déjà masqué")

        avis.signalements.add(client.email)

    def avis_visibles(self, produit: Produit) -> list[Avis]:
        return [
            avis
            for avis in self._avis
            if avis.produit == produit and avis.est_visible
        ]

    def note_moyenne(self, produit: Produit) -> Decimal | None:
        avis = self.avis_visibles(produit)

        if not avis:
            return None

        moyenne = sum(Decimal(a.note) for a in avis) / Decimal(len(avis))
        return moyenne.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
