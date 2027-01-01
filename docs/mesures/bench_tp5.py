
"""Mesures de performances du TP5 : arbres et complexité."""

from __future__ import annotations

import csv
import random
import statistics
import time
from bisect import bisect_left, bisect_right
from pathlib import Path

import matplotlib.pyplot as plt

from soukconnect.arbre_prix import ArbrePrix, filtrer_lineaire
from soukconnect.montant import Montant
from soukconnect.produit import ProduitEnStock

GRAINE = 42
TAILLES = [1_000, 10_000, 100_000]
NB_SERIES = 5
NB_FOURCHETTES = 20

DOSSIER = Path("docs/mesures")
FICHIER_CSV = DOSSIER / "resultats_tp5.csv"
FICHIER_IMAGE = DOSSIER / "courbe_tp5.png"


def creer_produits(n: int) -> list[ProduitEnStock]:
    """Crée n produits avec des prix aléatoires reproductibles."""
    hasard = random.Random(GRAINE)

    return [
        ProduitEnStock(
            f"ART-{i % 9999 + 1:04d}",
            f"Produit {i}",
            Montant(str(hasard.randint(10, 900))),
            1,
        )
        for i in range(n)
    ]


def creer_fourchettes() -> list[tuple[Montant, Montant]]:
    """Crée 20 fourchettes de prix."""
    return [
        (Montant(str(100 + i * 30)), Montant(str(110 + i * 30)))
        for i in range(NB_FOURCHETTES)
    ]


def mesurer(fonction) -> float:
    """Retourne le temps d'exécution en millisecondes."""
    debut = time.perf_counter()
    fonction()
    fin = time.perf_counter()
    return (fin - debut) * 1000


def mediane_mesures(fonction) -> float:
    """Calcule la médiane de cinq mesures."""
    temps = [
        mesurer(fonction)
        for _ in range(NB_SERIES)
    ]
    return statistics.median(temps)


def rechercher_bisect(
    cles: list,
    produits_tries: list[ProduitEnStock],
    minimum: Montant,
    maximum: Montant,
) -> list[ProduitEnStock]:
    """Recherche une fourchette dans une liste triée."""
    debut = bisect_left(cles, minimum.valeur)
    fin = bisect_right(cles, maximum.valeur)
    return produits_tries[debut:fin]


def mesurer_construction_degeneree() -> None:
    """Mesure la construction d'un arbre avec des prix triés."""
    print("\nConstruction d'un arbre dégénéré :")

    for n in [1_000, 2_000, 4_000]:
        produits = [
            ProduitEnStock(
                f"TRI-{i + 1:04d}",
                f"Produit {i}",
                Montant(str(i + 1)),
                1,
            )
            for i in range(n)
        ]

        arbre = ArbrePrix()

        debut = time.perf_counter()

        for produit in produits:
            arbre.inserer(produit)

        duree = (time.perf_counter() - debut) * 1000

        print(
            f"n = {n:>5} | "
            f"hauteur = {arbre.hauteur():>5} | "
            f"temps = {duree:.2f} ms"
        )


def main() -> None:
    """Exécute les mesures et enregistre les résultats."""
    DOSSIER.mkdir(parents=True, exist_ok=True)

    fourchettes = creer_fourchettes()
    resultats = []

    print("Mesures TP5 : recherche de produits")
    print("-" * 75)
    print(
        f"{'n':>10} | {'Hauteur':>10} | "
        f"{'Linéaire (ms)':>15} | {'Arbre (ms)':>12} | "
        f"{'Bisect (ms)':>12}"
    )
    print("-" * 75)

    for n in TAILLES:
        produits = creer_produits(n)

        arbre = ArbrePrix()
        for produit in produits:
            arbre.inserer(produit)

        produits_tries = sorted(
            produits,
            key=lambda produit: produit.prix.valeur,
        )

        cles = [
            produit.prix.valeur for produit in produits_tries
        ]

        def tester_lineaire(produits=produits):
            for minimum, maximum in fourchettes:
                filtrer_lineaire(produits, minimum, maximum)

        def tester_arbre(arbre=arbre):
            for minimum, maximum in fourchettes:
                arbre.rechercher_intervalle(minimum, maximum)

        def tester_bisect(
            cles=cles,
            produits_tries=produits_tries,
        ):
            for minimum, maximum in fourchettes:
                rechercher_bisect(
                    cles,
                    produits_tries,
                    minimum,
                    maximum,
                )

        temps_lineaire = mediane_mesures(tester_lineaire)
        temps_arbre = mediane_mesures(tester_arbre)
        temps_bisect = mediane_mesures(tester_bisect)

        hauteur = arbre.hauteur()

        ligne = {
            "n": n,
            "hauteur": hauteur,
            "lineaire_ms": round(temps_lineaire, 4),
            "arbre_ms": round(temps_arbre, 4),
            "bisect_ms": round(temps_bisect, 4),
        }
        resultats.append(ligne)

        print(
            f"{n:>10} | {hauteur:>10} | "
            f"{temps_lineaire:>15.4f} | "
            f"{temps_arbre:>12.4f} | "
            f"{temps_bisect:>12.4f}"
        )

    with FICHIER_CSV.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as fichier:
        colonnes = [
            "n",
            "hauteur",
            "lineaire_ms",
            "arbre_ms",
            "bisect_ms",
        ]
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(resultats)

    tailles = [r["n"] for r in resultats]

    plt.figure(figsize=(9, 6))
    plt.loglog(
        tailles,
        [r["lineaire_ms"] for r in resultats],
        marker="o",
        label="Filtre linéaire",
    )
    plt.loglog(
        tailles,
        [r["arbre_ms"] for r in resultats],
        marker="o",
        label="Arbre binaire",
    )
    plt.loglog(
        tailles,
        [r["bisect_ms"] for r in resultats],
        marker="o",
        label="Liste triée + bisect",
    )

    plt.xlabel("Nombre de produits (n)")
    plt.ylabel("Temps (ms)")
    plt.title("Comparaison des performances - TP5")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FICHIER_IMAGE, dpi=150)
    plt.close()

    print("\nFichiers enregistrés :")
    print(FICHIER_CSV)
    print(FICHIER_IMAGE)

    mesurer_construction_degeneree()


if __name__ == "__main__":
    main()
