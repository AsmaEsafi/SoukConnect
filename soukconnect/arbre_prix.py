
"""Arbre binaire de recherche (ABR) des produits, ordonné par prix."""

from __future__ import annotations

from collections import deque

from soukconnect.montant import Montant
from soukconnect.produit import Produit


class _Noeud:
    __slots__ = ("droite", "gauche", "prix", "produits")

    def __init__(self, produit: Produit):
        self.prix = produit.prix
        self.produits = [produit]
        self.gauche: _Noeud | None = None
        self.droite: _Noeud | None = None


class ArbrePrix:
    """Arbre binaire de recherche ordonné par prix."""

    def __init__(self) -> None:
        self._racine: _Noeud | None = None
        self._taille = 0

    def inserer(self, produit: Produit) -> None:
        nouveau = _Noeud(produit)

        if self._racine is None:
            self._racine = nouveau
            self._taille += 1
            return

        courant = self._racine

        while True:
            if produit.prix.valeur == courant.prix.valeur:
                courant.produits.append(produit)
                self._taille += 1
                return

            if produit.prix.valeur < courant.prix.valeur:
                if courant.gauche is None:
                    courant.gauche = nouveau
                    self._taille += 1
                    return

                courant = courant.gauche

            else:
                if courant.droite is None:
                    courant.droite = nouveau
                    self._taille += 1
                    return

                courant = courant.droite

    def rechercher_intervalle(
        self,
        prix_min: Montant,
        prix_max: Montant
    ) -> list[Produit]:

        bas = prix_min.valeur
        haut = prix_max.valeur

        if bas > haut:
            return []

        resultat = []
        pile = []
        courant = self._racine

        while courant is not None or pile:

            while courant is not None:
                if courant.prix.valeur < bas:
                    courant = courant.droite
                else:
                    pile.append(courant)
                    courant = courant.gauche

            if pile:
                courant = pile.pop()

                if courant.prix.valeur <= haut:
                    resultat.extend(courant.produits)
                    courant = courant.droite
                else:
                    courant = None

        return resultat

    def minimum(self) -> Montant | None:
        if self._racine is None:
            return None

        courant = self._racine

        while courant.gauche is not None:
            courant = courant.gauche

        return courant.prix

    def maximum(self) -> Montant | None:
        if self._racine is None:
            return None

        courant = self._racine

        while courant.droite is not None:
            courant = courant.droite

        return courant.prix

    def hauteur(self) -> int:
        if self._racine is None:
            return 0

        file = deque([(self._racine, 1)])
        hauteur_max = 0

        while file:
            noeud, niveau = file.popleft()
            hauteur_max = max(hauteur_max, niveau)

            if noeud.gauche is not None:
                file.append((noeud.gauche, niveau + 1))

            if noeud.droite is not None:
                file.append((noeud.droite, niveau + 1))

        return hauteur_max

    def __len__(self) -> int:
        return self._taille


def filtrer_lineaire(
    produits: list[Produit],
    prix_min: Montant,
    prix_max: Montant
) -> list[Produit]:

    bas = prix_min.valeur
    haut = prix_max.valeur

    return sorted(
        [
            produit
            for produit in produits
            if bas <= produit.prix.valeur <= haut
        ],
        key=lambda produit: produit.prix.valeur
    )
