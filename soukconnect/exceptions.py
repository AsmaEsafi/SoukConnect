
"""Exceptions métier de SoukConnect."""


class ErreurSoukConnectError(Exception):
    """Classe mère de toutes les erreurs métier."""


class StockInsuffisantError(ErreurSoukConnectError):
    """Le stock disponible est insuffisant."""

    def __init__(self, sku: str, demande: int, disponible: int):
        super().__init__(
            f"Stock insuffisant pour {sku} : "
            f"{demande} demandé(s), {disponible} disponible(s)"
        )
        self.sku = sku
        self.demande = demande
        self.disponible = disponible


class QuantiteInvalideError(ErreurSoukConnectError):
    """La quantité demandée est invalide."""


class PanierVideError(ErreurSoukConnectError):
    """Le panier ne contient aucun produit."""


class TransitionInterditeError(ErreurSoukConnectError):
    """Une transition de statut est interdite."""


class PaiementRefuseError(ErreurSoukConnectError):
    """Le paiement a été refusé."""


# Anciens noms conservés pour la compatibilité avec le reste du projet.
StockInsuffisant = StockInsuffisantError
QuantiteInvalide = QuantiteInvalideError
PanierVide = PanierVideError
TransitionInterdite = TransitionInterditeError
PaiementRefuse = PaiementRefuseError
