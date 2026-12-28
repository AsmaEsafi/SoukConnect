import pytest

from soukconnect.exceptions import PaiementRefuse
from soukconnect.montant import Montant
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleSimulee,
    numero_carte_valide,
)


def test_numero_carte_valide():
    assert numero_carte_valide("4111 1111 1111 1111")


def test_numero_carte_invalide():
    assert not numero_carte_valide("1234567890123456")


def test_paiement_carte():
    passerelle = PasserelleSimulee()
    paiement = PaiementCarte("4111111111111111", passerelle)

    recu = paiement.payer(Montant("250"))

    assert recu.moyen == "Carte bancaire"
    assert recu.montant == Montant("250")
    assert recu.encaisse is True
    assert recu.reference.startswith("TX-")


def test_paiement_virement():
    paiement = PaiementVirement()

    recu = paiement.payer(Montant("500"))

    assert recu.moyen == "Virement bancaire"
    assert recu.encaisse is False
    assert recu.reference.startswith("VIR-")


def test_paiement_livraison():
    paiement = PaiementLivraison()

    recu = paiement.payer(Montant("300"))

    assert recu.moyen == "Paiement à la livraison"
    assert recu.encaisse is False


def test_paiement_livraison_plafond_depasse():
    paiement = PaiementLivraison()

    with pytest.raises(PaiementRefuse):
        paiement.payer(Montant("3500"))


def test_paiement_mobile():
    paiement = PaiementMobile("0612345678")

    recu = paiement.payer(Montant("100"))

    assert recu.moyen == "Paiement mobile"
    assert recu.encaisse is True
    assert recu.reference.startswith("MOB-")


def test_paiement_mobile_numero_invalide():
    with pytest.raises(ValueError):
        PaiementMobile("0512345678")
