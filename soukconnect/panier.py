
"""Le panier : ce que le client s'apprête à commander."""

from __future__ import annotations

from soukconnect.client import Client
from soukconnect.montant import Montant
from soukconnect.produit import Produit, verifier_quantite


class LignePanier:
    """Un produit et sa quantité dans le panier."""

    def __init__(self, produit: Produit, quantite: int):
        verifier_quantite(quantite)
        self.produit = produit
        self.quantite = quantite

    def sous_total(self) -> Montant:
        return self.produit.prix * self.quantite

    def __repr__(self) -> str:
        return f"LignePanier({self.produit.sku!r}, quantite={self.quantite})"


class Panier:
    """Le panier d'un client.

    Le panier vérifie la disponibilité mais ne réserve pas le stock :
    la réservation a lieu quand la commande est passée.
    """

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: Produit) -> int:
        """Quantité de ce produit dans le panier (0 s'il n'y est pas)."""
        if produit.sku in self._lignes:
            return self._lignes[produit.sku].quantite
        return 0

    def ajouter(self, produit: Produit, quantite: int = 1) -> None:
        """Ajoute ou cumule ; vérifie la disponibilité du total."""
        verifier_quantite(quantite)

        nouvelle_quantite = self.quantite_de(produit) + quantite
        produit.verifier_disponibilite(nouvelle_quantite)

        self._lignes[produit.sku] = LignePanier(produit, nouvelle_quantite)

    def retirer(self, produit: Produit, quantite: int | None = None) -> None:
        """Retire une quantité, ou toute la ligne si quantite vaut None."""
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)

        if quantite is None:
            del self._lignes[produit.sku]
            return

        verifier_quantite(quantite)

        quantite_actuelle = self.quantite_de(produit)

        if quantite >= quantite_actuelle:
            del self._lignes[produit.sku]
        else:
            self._lignes[produit.sku] = LignePanier(
                produit, quantite_actuelle - quantite
            )

    def changer_quantite(self, produit: Produit, quantite: int) -> None:
        """Remplace la quantité actuelle par une nouvelle quantité."""
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)

        verifier_quantite(quantite)
        produit.verifier_disponibilite(quantite)

        self._lignes[produit.sku] = LignePanier(produit, quantite)

    def nombre_articles(self) -> int:
        return sum(ligne.quantite for ligne in self._lignes.values())

    def sous_total(self) -> Montant:
        total = Montant("0.00")

        for ligne in self._lignes.values():
            total = total + ligne.sous_total()

        return total

    def est_vide(self) -> bool:
        return len(self._lignes) == 0

    def vider(self) -> None:
        self._lignes.clear()
