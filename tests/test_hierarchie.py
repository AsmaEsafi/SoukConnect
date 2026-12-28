
from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.montant import Montant
from soukconnect.panier import Panier
from soukconnect.produit import (
    Produit,
    ProduitEnStock,
    ProduitNumerique,
    ProduitSurMesure,
)

ZARBIA = Cooperative("Coopérative Zarbia", "Azilal")


def tajine() -> ProduitEnStock:
    return ProduitEnStock(
        "POT-12",
        "Tajine de Safi",
        Montant("220"),
        5,
        poids_kg=Decimal("2.5"),
    )


def tapis_sur_mesure() -> ProduitSurMesure:
    return ProduitSurMesure(
        "TAP-90",
        "Tapis Azilal sur mesure",
        Montant("2400"),
        21,
        Decimal("6"),
        ZARBIA,
    )


def atelier_en_ligne() -> ProduitNumerique:
    return ProduitNumerique(
        "ATL-01",
        "Atelier en ligne : initiation au tissage",
        Montant("150"),
    )


def tous_les_produits() -> list[Produit]:
    return [tajine(), tapis_sur_mesure(), atelier_en_ligne()]


def test_produit_est_abstrait():
    with pytest.raises(TypeError):
        Produit("ABC-123", "Générique", Montant("10"))


def test_un_sur_mesure_est_toujours_disponible():
    assert tapis_sur_mesure().est_disponible(50)


def test_delai_du_sur_mesure_inclut_la_fabrication():
    assert tapis_sur_mesure().delai_livraison_jours() == 21 + 3


def test_un_produit_numerique_ne_pese_rien():
    produit = atelier_en_ligne()

    assert produit.poids_kg == Decimal("0")
    assert produit.delai_livraison_jours() == 0


@pytest.mark.parametrize(
    "produit",
    tous_les_produits(),
    ids=lambda p: type(p).__name__,
)
def test_substitution_de_liskov(produit):
    """Tout produit peut être commandé avec le même code."""
    panier = Panier(
        Client("Youssef", "youssef@example.ma", "Casablanca")
    )

    panier.ajouter(produit, 1)
    commande = Commande.depuis_panier(panier)

    assert commande.frais_livraison().valeur >= 0
    assert commande.delai_livraison_jours() >= 0


def test_une_commande_uniquement_numerique_ne_paie_pas_de_livraison():
    panier = Panier(
        Client("Youssef", "youssef@example.ma", "Casablanca")
    )

    panier.ajouter(atelier_en_ligne(), 1)

    assert Commande.depuis_panier(panier).frais_livraison() == Montant("0")


def test_le_delai_d_une_commande_est_celui_du_produit_le_plus_long():
    panier = Panier(
        Client("Youssef", "youssef@example.ma", "Casablanca")
    )

    panier.ajouter(tajine(), 1)
    panier.ajouter(tapis_sur_mesure(), 1)

    assert Commande.depuis_panier(panier).delai_livraison_jours() == 24


def test_valeur_stock_polymorphe():
    cooperative = Cooperative("Coopérative Mixte", "Safi")

    produits = [
        ProduitEnStock(
            "POT-12",
            "Tajine",
            Montant("220"),
            5,
            cooperative,
        ),
        ProduitSurMesure(
            "TAP-90",
            "Tapis",
            Montant("2400"),
            21,
            Decimal("6"),
            cooperative,
        ),
    ]

    for produit in produits:
        cooperative.publier(produit)

    # Seul le tajine est en stock
    assert cooperative.valeur_stock() == Montant("1100")
