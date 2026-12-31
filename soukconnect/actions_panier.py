
"""Actions du panier : annuler et rétablir avec le pattern Command."""

from __future__ import annotations

from typing import Protocol

from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit


class Action(Protocol):
    """Contrat commun à toutes les actions."""

    @property
    def description(self) -> str:
        ...

    def executer(self) -> None:
        ...

    def annuler(self) -> None:
        ...


class AjouterArticle:
    """Ajoute un produit au panier."""

    def __init__(
        self, panier: Panier, produit: Produit, quantite: int = 1
    ) -> None:
        self._panier = panier
        self._produit = produit
        self._quantite = quantite

    @property
    def description(self) -> str:
        return f"Ajouter {self._quantite} article(s) : {self._produit.sku}"

    def executer(self) -> None:
        self._panier.ajouter(self._produit, self._quantite)

    def annuler(self) -> None:
        self._panier.retirer(self._produit, self._quantite)


class RetirerArticle:
    """Retire un produit du panier et mémorise sa quantité."""

    def __init__(
        self, panier: Panier, produit: Produit
    ) -> None:
        self._panier = panier
        self._produit = produit
        self._quantite_avant = 0

    @property
    def description(self) -> str:
        return f"Retirer l'article : {self._produit.sku}"

    def executer(self) -> None:
        self._quantite_avant = self._panier.quantite_de(self._produit)

        if self._quantite_avant == 0:
            raise KeyError(self._produit.sku)

        self._panier.retirer(self._produit)

    def annuler(self) -> None:
        if self._quantite_avant > 0:
            self._panier.ajouter(
                self._produit, self._quantite_avant
            )


class ChangerQuantite:
    """Modifie la quantité d'un produit dans le panier."""

    def __init__(
        self,
        panier: Panier,
        produit: Produit,
        nouvelle_quantite: int,
    ) -> None:
        self._panier = panier
        self._produit = produit
        self._nouvelle_quantite = nouvelle_quantite
        self._ancienne_quantite: int | None = None

    @property
    def description(self) -> str:
        return f"Changer la quantité : {self._produit.sku}"

    def executer(self) -> None:
        if self._ancienne_quantite is None:
            self._ancienne_quantite = self._panier.quantite_de(
                self._produit
            )

            if self._ancienne_quantite == 0:
                raise KeyError(self._produit.sku)

        self._panier.changer_quantite(
            self._produit, self._nouvelle_quantite
        )

    def annuler(self) -> None:
        if self._ancienne_quantite is not None:
            self._panier.changer_quantite(
                self._produit, self._ancienne_quantite
            )


class Historique:
    """Gère les actions annulables et rétablissables."""

    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()

    def executer(self, action: Action) -> None:
        """Exécute une action et l'ajoute à l'historique."""
        action.executer()
        self._annulables.empiler(action)

        # Une nouvelle action efface l'historique Redo.
        self._retablissables.vider()

    def annuler(self) -> None:
        """Annule la dernière action exécutée."""
        if self._annulables.est_vide():
            return

        action = self._annulables.depiler()
        action.annuler()
        self._retablissables.empiler(action)

    def retablir(self) -> None:
        """Rétablit la dernière action annulée."""
        if self._retablissables.est_vide():
            return

        action = self._retablissables.depiler()
        action.executer()
        self._annulables.empiler(action)

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()
