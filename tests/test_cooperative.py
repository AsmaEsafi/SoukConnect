
import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.montant import Montant
from soukconnect.produit import ProduitEnStock


def test_une_cooperative_ne_peut_pas_publier_le_produit_dune_autre():
    coop_a = Cooperative("Coop A", "Essaouira")
    coop_b = Cooperative("Coop B", "Agadir")

    produit = ProduitEnStock(
        "ARG-250",
        "Huile d'argan",
        Montant("149.90"),
        20,
        coop_a,
    )

    with pytest.raises(ValueError):
        coop_b.publier(produit)
