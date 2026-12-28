
"""Objet représentant une somme d'argent en dirhams."""

from decimal import Decimal


class Montant:
    def __init__(self, valeur: Decimal | str | int):
        self.valeur = Decimal(valeur).quantize(Decimal("0.01"))

    def __add__(self, autre):
        if not isinstance(autre, Montant):
            return NotImplemented
        return Montant(self.valeur + autre.valeur)

    def __mul__(self, quantite: int):
        return Montant(self.valeur * quantite)

    def __eq__(self, autre):
        if not isinstance(autre, Montant):
            return NotImplemented
        return self.valeur == autre.valeur

    def __str__(self):
        valeur_formatee = f"{self.valeur:.2f}".replace(".", ",")
        return f"{valeur_formatee} DH"

    def __repr__(self):
        return f"Montant('{self.valeur}')"
