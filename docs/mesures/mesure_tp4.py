
from collections import deque

from outils_mesure import mesurer


def mesurer_recherche(n: int) -> None:
    """Compare la recherche dans une liste et dans un dictionnaire."""
    produits = [f"ART-{i}" for i in range(n)]
    catalogue = {sku: sku for sku in produits}

    cible = produits[-1]

    temps_liste = mesurer(
        lambda: next(p for p in produits if p == cible)
    )

    temps_dict = mesurer(
        lambda: catalogue[cible]
    )

    print(f"\nRecherche avec {n} produits")
    print(f"Liste       : {temps_liste:.8f} secondes")
    print(f"Dictionnaire: {temps_dict:.8f} secondes")


def mesurer_suppression(n: int) -> None:
    """Compare list.pop(0) et deque.popleft()."""

    def supprimer_liste():
        elements = list(range(n))
        while elements:
            elements.pop(0)

    def supprimer_deque():
        elements = deque(range(n))
        while elements:
            elements.popleft()

    temps_liste = mesurer(supprimer_liste, repetitions=3)
    temps_deque = mesurer(supprimer_deque, repetitions=3)

    print(f"\nSuppression de {n} éléments")
    print(f"Liste pop(0) : {temps_liste:.8f} secondes")
    print(f"Deque       : {temps_deque:.8f} secondes")


if __name__ == "__main__":
    for taille in (1_000, 10_000, 100_000):
        mesurer_recherche(taille)
        mesurer_suppression(taille)
