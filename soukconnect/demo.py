
"""Scénario de démonstration de SoukConnect."""

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.montant import Montant
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


def main() -> None:
    # Fatima publie deux produits de sa coopérative.
    mogador = Cooperative("Coopérative Argan Mogador", "Essaouira")

    huile = ProduitEnStock(
        "ARG-250",
        "Huile d'argan 250 ml",
        Montant("149.90"),
        20,
        mogador,
    )

    amlou = ProduitEnStock(
        "ARG-310",
        "Amlou aux amandes 300 g",
        Montant("89.00"),
        12,
        mogador,
    )

    mogador.publier(huile)
    mogador.publier(amlou)

    # Youssef remplit son panier puis commande.
    youssef = Client(
        "Youssef Alaoui",
        "youssef@example.ma",
        "Casablanca",
    )

    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.ajouter(amlou)

    commande = Commande.depuis_panier(panier)

    # Paiement à la livraison.
    recu = commande.payer(PaiementLivraison())

    print(f"Commande : {commande.numero}")
    print(f"Client   : {commande.client.nom}")
    print(f"Statut   : {commande.statut.value}")
    print(f"Total     : {commande.total()}")
    print(f"Reçu : {recu}")
    print(f"Poids : {commande.poids_kg()} kg")
    print(f"Délai : {commande.delai_livraison_jours()} jours")


if __name__ == "__main__":
    main()
