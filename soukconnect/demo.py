"""Scénario de démonstration : python -m soukconnect.demo"""

from soukconnect.montant import Montant
from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.panier import Panier
from soukconnect.produit import Produit


def main() -> None:
    # Fatima publie deux produits de sa coopérative
    mogador = Cooperative("Coopérative Argan Mogador", "Essaouira")
    huile = Produit("ARG-250", "Huile d'argan 250 ml", Montant("149.90"), 20, mogador)
    amlou = Produit("ARG-310", "Amlou aux amandes 300 g", Montant("89.00"), 12, mogador)
    mogador.publier(huile)
    mogador.publier(amlou)

    # Youssef remplit son panier puis commande
    youssef = Client("Youssef Alaoui", "youssef@example.ma", "Casablanca")
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.ajouter(amlou)
    commande = Commande.depuis_panier(panier)
    commande.payer()

    print(f"Commande {commande.numero} — {commande.statut.value}")

    for ligne in commande.lignes:
        print(f"  {ligne.quantite} × {ligne.produit.nom} : {ligne.sous_total()}")

    print(f"  Livraison : {commande.frais_livraison()}")
    print(f"  Total     : {commande.total()}")
    print(f"Stock restant d'huile : {huile.stock}")


if __name__ == "__main__":
    main()