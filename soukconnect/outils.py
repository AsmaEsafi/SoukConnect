
"""Fonctions utilitaires partagées par tout le projet."""

from decimal import ROUND_HALF_UP, Decimal

from soukconnect.montant import Montant

CENTIME = Decimal("0.01")


def arrondir(montant: Decimal) -> Decimal:
    """Arrondit une valeur au centime."""

    return montant.quantize(CENTIME, rounding=ROUND_HALF_UP)


def formater_prix(montant: Montant | Decimal) -> str:
    """Formate un montant en dirhams."""

    if isinstance(montant, Montant):
        valeur = montant.valeur
    elif isinstance(montant, Decimal):
        valeur = montant
    else:
        raise TypeError("Le montant doit être un Montant ou un Decimal.")

    valeur = arrondir(valeur)

    texte = f"{valeur:,.2f}"
    texte = texte.replace(",", " ").replace(".", ",")

    return f"{texte} DH"
