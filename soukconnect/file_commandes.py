
"""Files FIFO : premier arrivé, premier servi."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator

from soukconnect.commande import Commande, StatutCommande


class FileVideError(Exception):
    """On a demandé le premier élément d'une file vide."""


class _Noeud[T]:
    """Un élément d'une liste chaînée."""

    __slots__ = ("suivant", "valeur")

    def __init__(self, valeur: T):
        self.valeur = valeur
        self.suivant: _Noeud[T] | None = None


class FileChainee[T]:
    """File chaînée : enfiler et défiler en O(1)."""

    def __init__(self) -> None:
        self._tete: _Noeud[T] | None = None
        self._queue: _Noeud[T] | None = None
        self._taille = 0

    def enfiler(self, valeur: T) -> None:
        """Ajoute un élément à la fin."""
        noeud = _Noeud(valeur)

        if self._queue is None:
            self._tete = noeud
        else:
            self._queue.suivant = noeud

        self._queue = noeud
        self._taille += 1

    def defiler(self) -> T:
        """Retire et renvoie le premier élément."""
        if self._tete is None:
            raise FileVideError("La file est vide")

        noeud = self._tete
        self._tete = noeud.suivant

        if self._tete is None:
            self._queue = None

        self._taille -= 1
        return noeud.valeur

    def tete(self) -> T:
        """Consulte le premier élément sans le retirer."""
        if self._tete is None:
            raise FileVideError("La file est vide")

        return self._tete.valeur

    def est_vide(self) -> bool:
        return self._taille == 0

    def __len__(self) -> int:
        return self._taille

    def __iter__(self) -> Iterator[T]:
        noeud = self._tete

        while noeud is not None:
            yield noeud.valeur
            noeud = noeud.suivant


class FileCommandes:
    """Les commandes payées, à préparer dans leur ordre d'arrivée."""

    def __init__(self) -> None:
        self._file: deque[Commande] = deque()

    def ajouter(self, commande: Commande) -> None:
        """Ajoute uniquement une commande payée."""
        if commande.statut is not StatutCommande.PAYEE:
            raise ValueError(
                "Seules les commandes payées peuvent être préparées"
            )

        self._file.append(commande)

    def prochaine(self) -> Commande:
        """Retire et renvoie la première commande."""
        if not self._file:
            raise FileVideError("La file est vide")

        return self._file.popleft()

    def consulter(self) -> Commande | None:
        """Consulte la prochaine commande sans la retirer."""
        if not self._file:
            return None

        return self._file[0]

    def position(self, numero: str) -> int:
        """Renvoie le rang d'une commande, en commençant par 1."""
        for rang, commande in enumerate(self._file, start=1):
            if commande.numero == numero:
                return rang

        raise KeyError(numero)

    def __len__(self) -> int:
        return len(self._file)

FileVide = FileVideError
