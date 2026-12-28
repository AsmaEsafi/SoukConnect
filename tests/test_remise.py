
"""Tests des politiques de remise de SoukConnect."""

from soukconnect.montant import Montant
from soukconnect.remise import (
    RemisePro,
    RemiseRamadan,
    SansRemise,
)


def test_sans_remise():
    montant = Montant("200")

    resultat = SansRemise().appliquer(montant)

    assert resultat == Montant("200")


def test_remise_ramadan_15_pourcent():
    montant = Montant("200")

    resultat = RemiseRamadan().appliquer(montant)

    assert resultat == Montant("170")


def test_remise_pro_10_pourcent():
    montant = Montant("200")

    resultat = RemisePro().appliquer(montant)

    assert resultat == Montant("180")


def test_remise_ramadan_sur_un_montant_avec_centimes():
    montant = Montant("149.90")

    resultat = RemiseRamadan().appliquer(montant)

    assert resultat == Montant("127.42")


def test_remise_pro_sur_un_montant_avec_centimes():
    montant = Montant("149.90")

    resultat = RemisePro().appliquer(montant)

    assert resultat == Montant("134.91")


def test_sans_remise_ne_modifie_pas_le_montant():
    montant = Montant("350.50")

    resultat = SansRemise().appliquer(montant)

    assert resultat == montant


def test_les_remises_ne_modifient_pas_le_montant_initial():
    montant = Montant("200")

    RemiseRamadan().appliquer(montant)

    assert montant == Montant("200")
