
"""Catalogue des produits avec indexation par SKU et coopérative."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator

from soukconnect.produit import Produit


class Catalogue:
    """Catalogue permettant de retrouver rapidement les produits."""

    def __init__(self) -> None:
        # Index principal : SKU -> Produit
        self._produits: dict[str, Produit] = {}

        # Index secondaire : nom de coopérative -> liste de produits
        self._par_cooperative: defaultdict[str, list[Produit]] = (
            defaultdict(list)
        )

    def ajouter(self, produit: Produit) -> None:
        """Ajoute un produit au catalogue."""
        if produit.sku in self._produits:
            raise ValueError(f"Le SKU {produit.sku} existe déjà")

        self._produits[produit.sku] = produit

        if produit.cooperative is not None:
            nom = produit.cooperative.nom
            self._par_cooperative[nom].append(produit)

    def trouver(self, sku: str) -> Produit:
        """Recherche un produit par son SKU en O(1) en moyenne."""
        try:
            return self._produits[sku]
        except KeyError:
            raise KeyError(sku) from None

    def rechercher_lineaire(self, sku: str) -> Produit:
        """Recherche un produit en parcourant toute la liste."""
        for produit in self._produits.values():
            if produit.sku == sku:
                return produit

        raise KeyError(sku)

    def retirer(self, sku: str) -> Produit:
        """Retire un produit du catalogue."""
        produit = self.trouver(sku)
        del self._produits[sku]

        if produit.cooperative is not None:
            nom = produit.cooperative.nom
            self._par_cooperative[nom].remove(produit)

            if not self._par_cooperative[nom]:
                del self._par_cooperative[nom]

        return produit

    def par_cooperative(self, nom: str) -> tuple[Produit, ...]:
        """Retourne les produits d'une coopérative."""
        return tuple(self._par_cooperative.get(nom, []))

    def __contains__(self, sku: str) -> bool:
        return sku in self._produits

    def __len__(self) -> int:
        return len(self._produits)

    def __iter__(self) -> Iterator[Produit]:
        return iter(self._produits.values())
