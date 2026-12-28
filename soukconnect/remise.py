"""Politiques de remise : pattern Strategy."""

from decimal import Decimal
from typing import Protocol

from soukconnect.montant import Montant


class PolitiqueRemise(Protocol):
    """Contrat de toutes les politiques de remise."""

    def appliquer(self, montant: Montant) -> Montant:
        ...


class SansRemise:
    """Aucune réduction."""

    def appliquer(self, montant: Montant) -> Montant:
        return montant


class RemiseRamadan:
    """Réduction de 15 %."""

    TAUX = Decimal("0.15")

    def appliquer(self, montant: Montant) -> Montant:
        resultat = montant.valeur * (Decimal("1") - self.TAUX)
        return Montant(resultat)


class RemisePro:
    """Réduction de 10 %."""

    TAUX = Decimal("0.10")

    def appliquer(self, montant: Montant) -> Montant:
        resultat = montant.valeur * (Decimal("1") - self.TAUX)
        return Montant(resultat)
