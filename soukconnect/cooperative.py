
"""La coopérative : le « locataire » de la plateforme SaaS."""

from __future__ import annotations

from typing import TYPE_CHECKING

from soukconnect.montant import Montant

if TYPE_CHECKING:
    from soukconnect.produit import Produit


class Cooperative:
    """Une coopérative d'artisans qui publie ses produits."""

    def __init__(self, nom: str, ville: str):
        if not nom.strip():
            raise ValueError("Le nom de la coopérative est obligatoire")

        self._nom = nom.strip()
        self._ville = ville.strip()
        self._produits: list[Produit] = []
        self._skus: set[str] = set()

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def ville(self) -> str:
        return self._ville

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits)

    def publier(self, produit: Produit) -> None:
        """Ajoute un produit au catalogue de la coopérative."""
        if produit.cooperative is not self:
            raise ValueError("Ce produit appartient à une autre coopérative")

        if produit.sku in self._skus:
            raise ValueError(f"Le SKU {produit.sku} est déjà publié")

        self._produits.append(produit)
        self._skus.add(produit.sku)

    def valeur_stock(self) -> Montant:
        """Calcule la valeur totale du stock physique."""
        total = Montant("0")

        for produit in self._produits:
            total = total + produit.valeur_stock()

        return total

    def __repr__(self) -> str:
        return f"Cooperative(nom={self._nom!r}, ville={self._ville!r})"
