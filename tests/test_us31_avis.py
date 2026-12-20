
"""US-31 · Avis clients. Tests des scénarios d'acceptation."""

from decimal import Decimal

import pytest

from soukconnect.avis import AvisRefuseError, ServiceAvis
from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier


def commande_livree(client, produit):
    panier = Panier(client)
    panier.ajouter(produit)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()
    return commande


def test_scenario_un_client_livre_note_le_produit(youssef, huile):
    service = ServiceAvis()
    commandes = [commande_livree(youssef, huile)]

    service.publier(
        youssef, huile, 5,
        "Huile parfumée, livraison rapide",
        commandes,
    )

    assert service.note_moyenne(huile) == Decimal("5.0")


def test_scenario_un_client_non_livre_ne_peut_pas_noter(youssef, huile):
    with pytest.raises(AvisRefuseError, match="reçu"):
        ServiceAvis().publier(
            youssef, huile, 4, "Pas encore reçu", commandes=[]
        )


@pytest.mark.parametrize("note", [0, 6])
def test_scenario_note_hors_limites(youssef, huile, note):
    commandes = [commande_livree(youssef, huile)]

    with pytest.raises(AvisRefuseError):
        ServiceAvis().publier(youssef, huile, note, "Avis", commandes)


def test_scenario_un_seul_avis_par_client_et_par_produit(youssef, huile):
    service = ServiceAvis()
    commandes = [commande_livree(youssef, huile)]

    service.publier(youssef, huile, 5, "Très bien", commandes)

    with pytest.raises(AvisRefuseError, match="seul avis"):
        service.publier(
            youssef, huile, 1, "Je change d'avis", commandes
        )


def test_scenario_un_avis_signale_trois_fois_est_masque(youssef, huile):
    service = ServiceAvis()
    commandes = [commande_livree(youssef, huile)]

    avis = service.publier(
        youssef, huile, 1, "Arnaque !", commandes
    )

    for i in range(3):
        client = Client(f"Client {i}", f"c{i}@example.ma", "Fès")
        service.signaler(avis, client)

    assert service.avis_visibles(huile) == []
    assert service.note_moyenne(huile) is None


def test_la_moyenne_est_arrondie_au_dixieme(youssef, huile):
    service = ServiceAvis()

    fatima = Client("Fatima", "fatima@example.ma", "Essaouira")
    amine = Client("Amine", "amine@example.ma", "Settat")

    for client, note in [
        (youssef, 5),
        (fatima, 4),
        (amine, 4),
    ]:
        commandes = [commande_livree(client, huile)]
        service.publier(client, huile, note, "", commandes)

    assert service.note_moyenne(huile) == Decimal("4.3")

def test_un_client_ne_peut_pas_signaler_deux_fois(youssef, huile):
    service = ServiceAvis()
    commandes = [commande_livree(youssef, huile)]
    avis = service.publier(youssef, huile, 5, "Très bien", commandes)

    client = Client("Fatima", "fatima@example.ma", "Casablanca")

    service.signaler(avis, client)
    service.signaler(avis, client)

    assert avis.est_visible


def test_un_commentaire_de_plus_de_500_caracteres_est_refuse(
    youssef, huile
):
    commandes = [commande_livree(youssef, huile)]

    with pytest.raises(AvisRefuseError):
        ServiceAvis().publier(
            youssef, huile, 5, "A" * 501, commandes
        )


def test_une_note_booleenne_est_refusee(youssef, huile):
    commandes = [commande_livree(youssef, huile)]

    with pytest.raises(AvisRefuseError):
        ServiceAvis().publier(
            youssef, huile, True, "Avis", commandes
        )
