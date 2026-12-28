
"""Les produits vendus par une coopérative."""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from decimal import Decimal

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.montant import Montant

MOTIF_SKU = re.compile(r"^[A-Z]{3}-[0-9]{2,4}$")
DELAI_EXPEDITION_JOURS = 3


def verifier_quantite(quantite: int) -> None:
    """Refuse toute quantité qui n'est pas un entier strictement positif."""
    if (
        isinstance(quantite, bool)
        or not isinstance(quantite, int)
        or quantite <= 0
    ):
        raise QuantiteInvalide(f"Quantité invalide : {quantite!r}")


class Produit(ABC):
    """Classe abstraite représentant un produit."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Montant,
        cooperative: Cooperative | None = None,
    ):
        if not MOTIF_SKU.match(sku):
            raise ValueError(f"SKU invalide : {sku!r} (attendu : ABC-123)")

        self._sku = sku
        self.nom = nom
        self.prix = prix
        self._cooperative = cooperative

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        if not valeur or not valeur.strip():
            raise ValueError("Le nom du produit est obligatoire")
        self._nom = valeur.strip()

    @property
    def prix(self) -> Montant:
        return self._prix

    @prix.setter
    def prix(self, valeur: Montant) -> None:
        if not isinstance(valeur, Montant):
            raise TypeError("Le prix doit être un Montant.")
        if valeur.valeur <= 0:
            raise ValueError("Le prix doit être strictement positif")
        self._prix = valeur

    @property
    def cooperative(self) -> Cooperative | None:
        return self._cooperative

    @property
    @abstractmethod
    def poids_kg(self) -> Decimal:
        """Retourne le poids du produit en kilogrammes."""

    @abstractmethod
    def delai_livraison_jours(self) -> int:
        """Retourne le délai de livraison du produit."""

    # --- Disponibilité et réservation ---

    def est_disponible(self, quantite: int = 1) -> bool:
        """Par défaut, un produit sans stock physique est disponible."""
        verifier_quantite(quantite)
        return True

    def verifier_disponibilite(self, quantite: int) -> None:
        """Vérifie la disponibilité du produit."""
        verifier_quantite(quantite)

    def reserver(self, quantite: int) -> None:
        """Réserve le produit. Par défaut, aucune gestion de stock."""
        self.verifier_disponibilite(quantite)

    def liberer(self, quantite: int) -> None:
        """Libère une réservation. Par défaut, aucune gestion de stock."""
        verifier_quantite(quantite)

    def valeur_stock(self) -> Montant:
        """Valeur du stock de ce produit. Zéro par défaut."""
        return Montant("0")

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, "
            f"nom={self._nom!r}, prix={self._prix})"
        )


class ProduitEnStock(Produit):
    """Un produit disponible dans le stock de la coopérative."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Montant,
        stock: int = 0,
        cooperative: Cooperative | None = None,
        poids_kg: Decimal = Decimal("0.1"),
    ):
        super().__init__(sku, nom, prix, cooperative)

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise ValueError(
                "Le stock initial doit être un entier positif ou nul"
            )

        self._stock = stock
        self._poids_kg = Decimal(str(poids_kg))

        if not self._poids_kg.is_finite() or self._poids_kg <= 0:
            raise ValueError("Le poids doit être strictement positif")

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return DELAI_EXPEDITION_JOURS

    @property
    def stock(self) -> int:
        return self._stock

    def est_disponible(self, quantite: int = 1) -> bool:
        verifier_quantite(quantite)
        return quantite <= self._stock

    def verifier_disponibilite(self, quantite: int) -> None:
        verifier_quantite(quantite)
        if not self.est_disponible(quantite):
            raise StockInsuffisant(self._sku, quantite, self._stock)

    def reserver(self, quantite: int) -> None:
        self.verifier_disponibilite(quantite)
        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        verifier_quantite(quantite)
        self._stock += quantite

    def valeur_stock(self) -> Montant:
        return self.prix * self._stock

    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, ProduitEnStock) and self._sku == autre._sku

    def __hash__(self) -> int:
        return hash(self._sku)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, nom={self._nom!r}, "
            f"prix={self._prix}, stock={self._stock})"
        )

    def __str__(self) -> str:
        return f"{self.nom} - {self.prix} (Stock : {self.stock})"


class ProduitSurMesure(Produit):
    """Un produit fabriqué à la demande du client."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Montant,
        delai_fabrication_jours: int,
        poids_kg: Decimal,
        cooperative: Cooperative | None = None,
    ):
        super().__init__(sku, nom, prix, cooperative)

        if (
            isinstance(delai_fabrication_jours, bool)
            or not isinstance(delai_fabrication_jours, int)
            or delai_fabrication_jours < 1
        ):
            raise ValueError(
                "Le délai de fabrication doit être au moins de 1 jour"
            )

        self._delai_fabrication_jours = delai_fabrication_jours
        self._poids_kg = Decimal(str(poids_kg))

        if not self._poids_kg.is_finite() or self._poids_kg <= 0:
            raise ValueError("Le poids doit être strictement positif")

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return self._delai_fabrication_jours + DELAI_EXPEDITION_JOURS


class ProduitNumerique(Produit):
    """Un produit numérique livré électroniquement."""

    @property
    def poids_kg(self) -> Decimal:
        return Decimal("0")

    def delai_livraison_jours(self) -> int:
        return 0
