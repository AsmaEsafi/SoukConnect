
"""Pile (LIFO) : le dernier élément empilé est le premier dépilé."""

from __future__ import annotations


class PileVideError(Exception):
    """On a demandé le sommet d'une pile vide."""


class Pile[T]:
    """Pile d'éléments de type T, adossée à une liste."""

    def __init__(self) -> None:
        self._elements: list[T] = []

    def empiler(self, element: T) -> None:
        """Ajoute un élément au sommet de la pile."""
        self._elements.append(element)

    def depiler(self) -> T:
        """Retire et renvoie le dernier élément ajouté."""
        if not self._elements:
            raise PileVideError("La pile est vide")
        return self._elements.pop()

    def sommet(self) -> T:
        """Renvoie le dernier élément sans le retirer."""
        if not self._elements:
            raise PileVideError("La pile est vide")
        return self._elements[-1]

    def est_vide(self) -> bool:
        """Indique si la pile ne contient aucun élément."""
        return not self._elements

    def vider(self) -> None:
        """Supprime tous les éléments de la pile."""
        self._elements.clear()

    def __len__(self) -> int:
        """Renvoie le nombre d'éléments."""
        return len(self._elements)
PileVide = PileVideError
