"""La commande : un panier validé, avec son cycle de vie."""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from soukconnect.client import Client
from soukconnect.exceptions import (
    PanierVide,
    StockInsuffisant,
    TransitionInterdite,
)
from soukconnect.montant import Montant
from soukconnect.paiement import MoyenPaiement, RecuPaiement
from soukconnect.panier import Panier
from soukconnect.produit import Produit
from soukconnect.remise import PolitiqueRemise, SansRemise

SEUIL_LIVRAISON_GRATUITE = Montant("500")
FRAIS_LIVRAISON = Montant("35")


class StatutCommande(Enum):
    EN_ATTENTE = "en attente de paiement"
    PAYEE = "payée"
    EXPEDIEE = "expédiée"
    LIVREE = "livrée"
    ANNULEE = "annulée"


TRANSITIONS: dict[StatutCommande, set[StatutCommande]] = {
    StatutCommande.EN_ATTENTE: {
        StatutCommande.PAYEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.PAYEE: {
        StatutCommande.EXPEDIEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.EXPEDIEE: {
        StatutCommande.LIVREE,
    },
    StatutCommande.LIVREE: set(),
    StatutCommande.ANNULEE: set(),
}


@dataclass(frozen=True)
class LigneCommande:
    """Une ligne figée au moment de la commande."""

    produit: Produit
    prix_unitaire: Montant
    quantite: int

    def sous_total(self) -> Montant:
        return self.prix_unitaire * self.quantite


class Commande:
    """Une commande passée par un client."""

    _numeros = itertools.count(1001)

    def __init__(
        self,
        client: Client,
        lignes: list[LigneCommande],
        remise: PolitiqueRemise | None = None,
    ):
        if not lignes:
            raise PanierVide("Une commande contient au moins une ligne")

        self._numero = f"SC-{next(Commande._numeros)}"
        self._client = client
        self._lignes = tuple(lignes)

        # Sans remise si aucune politique n'est fournie.
        self._remise = remise if remise is not None else SansRemise()

        self._statut = StatutCommande.EN_ATTENTE
        self._historique = [StatutCommande.EN_ATTENTE]
        self._recu: RecuPaiement | None = None

    @classmethod
    def depuis_panier(
        cls,
        panier: Panier,
        remise: PolitiqueRemise | None = None,
    ) -> Commande:
        """Réserve le stock, crée la commande et vide le panier."""

        if panier.est_vide():
            raise PanierVide("Le panier est vide")

        reservees: list[tuple[Produit, int]] = []

        try:
            for ligne in panier.lignes:
                ligne.produit.reserver(ligne.quantite)
                reservees.append((ligne.produit, ligne.quantite))

        except StockInsuffisant:
            # Annulation des réservations précédentes en cas d'échec.
            for produit, quantite in reservees:
                produit.liberer(quantite)
            raise

        lignes = [
            LigneCommande(
                ligne.produit,
                ligne.produit.prix,
                ligne.quantite,
            )
            for ligne in panier.lignes
        ]

        commande = cls(panier.client, lignes, remise)
        panier.vider()

        return commande

    # --- Lecture ---

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LigneCommande, ...]:
        return self._lignes

    @property
    def statut(self) -> StatutCommande:
        return self._statut

    @property
    def historique(self) -> tuple[StatutCommande, ...]:
        return tuple(self._historique)

    @property
    def recu(self) -> RecuPaiement | None:
        """Retourne le reçu du paiement, s'il existe."""
        return self._recu

    # --- Montants ---

    def sous_total_brut(self) -> Montant:
        """Calcule le prix des articles avant remise."""

        total = Montant("0")

        for ligne in self._lignes:
            total = total + ligne.sous_total()

        return total

    def sous_total(self) -> Montant:
        """Calcule le prix des articles après remise."""

        return self._remise.appliquer(self.sous_total_brut())

    def poids_kg(self) -> Decimal:
        """Calcule le poids total de la commande."""

        poids = (
            ligne.produit.poids_kg * ligne.quantite
            for ligne in self._lignes
        )

        return sum(poids, Decimal("0"))

    def frais_livraison(self) -> Montant:
        """Calcule les frais de livraison."""

        # Une commande sans poids correspond à des produits numériques.
        if self.poids_kg() == 0:
            return Montant("0")

        if self.sous_total().valeur > SEUIL_LIVRAISON_GRATUITE.valeur:
            return Montant("0")

        return FRAIS_LIVRAISON

    def total(self) -> Montant:
        """Retourne le montant final à payer."""

        return self.sous_total() + self.frais_livraison()

    def delai_livraison_jours(self) -> int:
        """Le délai correspond au produit le plus long à obtenir."""

        return max(
            ligne.produit.delai_livraison_jours()
            for ligne in self._lignes
        )

    # --- Cycle de vie ---

    def _verifier_transition(self, nouveau: StatutCommande) -> None:
        """Vérifie si le changement de statut est autorisé."""

        if nouveau not in TRANSITIONS[self._statut]:
            raise TransitionInterdite(
                f"{self._numero} : impossible de passer de "
                f"« {self._statut.value} » à « {nouveau.value} »"
            )

    def _changer_statut(self, nouveau: StatutCommande) -> None:
        """Change le statut et conserve son historique."""

        self._verifier_transition(nouveau)
        self._statut = nouveau
        self._historique.append(nouveau)

    def payer(self, moyen: MoyenPaiement) -> RecuPaiement:
        """Paie la commande avec le moyen choisi."""

        # Vérifier la transition AVANT de tenter le paiement.
        self._verifier_transition(StatutCommande.PAYEE)

        # Si le paiement échoue, la commande reste en attente.
        recu = moyen.payer(self.total())

        self._recu = recu
        self._changer_statut(StatutCommande.PAYEE)

        return recu

    def expedier(self) -> None:
        self._changer_statut(StatutCommande.EXPEDIEE)

    def livrer(self) -> None:
        self._changer_statut(StatutCommande.LIVREE)

    def annuler(self) -> None:
        """Annule la commande et remet les articles en stock."""

        self._changer_statut(StatutCommande.ANNULEE)

        for ligne in self._lignes:
            ligne.produit.liberer(ligne.quantite)

    def __repr__(self) -> str:
        return (
            f"Commande({self._numero}, "
            f"statut={self._statut.name}, total={self.total()})"
        )

    def __str__(self) -> str:
        return (
            f"Commande {self.numero} | "
            f"Client : {self.client.nom} | "
            f"Statut : {self.statut.value} | "
            f"Total : {self.total()}"
        )
