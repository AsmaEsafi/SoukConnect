
"""Tests des structures linéaires du TP4."""

from types import SimpleNamespace

import pytest

from soukconnect.actions_panier import (
    AjouterArticle,
    ChangerQuantite,
    Historique,
    RetirerArticle,
)
from soukconnect.catalogue import Catalogue
from soukconnect.commande import StatutCommande
from soukconnect.cooperative import Cooperative
from soukconnect.file_commandes import (
    FileChainee,
    FileCommandes,
    FileVide,
)
from soukconnect.pile import Pile, PileVide

# --------------------------------------------------
# 1. Tests de la pile
# --------------------------------------------------

def test_pile_est_vide_au_depart():
    pile = Pile()
    assert pile.est_vide()
    assert len(pile) == 0


def test_empiler_et_sommet():
    pile = Pile()
    pile.empiler(10)
    pile.empiler(20)

    assert pile.sommet() == 20
    assert len(pile) == 2


def test_depiler_respecte_lifo():
    pile = Pile()
    pile.empiler("A")
    pile.empiler("B")

    assert pile.depiler() == "B"
    assert pile.depiler() == "A"
    assert pile.est_vide()


def test_depiler_pile_vide():
    pile = Pile()

    with pytest.raises(PileVide):
        pile.depiler()


def test_sommet_pile_vide():
    pile = Pile()

    with pytest.raises(PileVide):
        pile.sommet()


def test_vider_pile():
    pile = Pile()
    pile.empiler(1)
    pile.empiler(2)

    pile.vider()

    assert pile.est_vide()
    assert len(pile) == 0


# --------------------------------------------------
# 2. Tests de la file chaînée
# --------------------------------------------------

def test_file_chainee_est_vide_au_depart():
    file = FileChainee()

    assert file.est_vide()
    assert len(file) == 0


def test_enfiler_et_tete():
    file = FileChainee()
    file.enfiler("A")
    file.enfiler("B")

    assert file.tete() == "A"
    assert len(file) == 2


def test_defiler_respecte_fifo():
    file = FileChainee()
    file.enfiler("A")
    file.enfiler("B")
    file.enfiler("C")

    assert file.defiler() == "A"
    assert file.defiler() == "B"
    assert file.defiler() == "C"
    assert file.est_vide()


def test_defiler_file_vide():
    file = FileChainee()

    with pytest.raises(FileVide):
        file.defiler()


def test_tete_file_vide():
    file = FileChainee()

    with pytest.raises(FileVide):
        file.tete()


def test_file_chainee_peut_reutiliser_apres_vidage():
    file = FileChainee()
    file.enfiler(1)

    assert file.defiler() == 1

    file.enfiler(2)

    assert file.tete() == 2
    assert file.defiler() == 2


def test_iteration_file_chainee():
    file = FileChainee()
    file.enfiler(1)
    file.enfiler(2)
    file.enfiler(3)

    assert list(file) == [1, 2, 3]


# --------------------------------------------------
# 3. Tests de la file de commandes
# --------------------------------------------------

def creer_commande(numero, statut=StatutCommande.PAYEE):
    return SimpleNamespace(numero=numero, statut=statut)


def test_file_commandes_ajouter():
    file = FileCommandes()
    commande = creer_commande("CMD-01")

    file.ajouter(commande)

    assert len(file) == 1
    assert file.consulter() is commande


def test_file_commandes_refuse_commande_non_payee():
    file = FileCommandes()
    commande = creer_commande(
        "CMD-02",
        StatutCommande.EN_ATTENTE,
    )

    with pytest.raises(ValueError):
        file.ajouter(commande)


def test_file_commandes_ordre_fifo():
    file = FileCommandes()
    c1 = creer_commande("CMD-01")
    c2 = creer_commande("CMD-02")

    file.ajouter(c1)
    file.ajouter(c2)

    assert file.prochaine() is c1
    assert file.prochaine() is c2


def test_file_commandes_consulter_sans_retirer():
    file = FileCommandes()
    commande = creer_commande("CMD-01")

    file.ajouter(commande)

    assert file.consulter() is commande
    assert len(file) == 1


def test_file_commandes_position():
    file = FileCommandes()
    file.ajouter(creer_commande("CMD-01"))
    file.ajouter(creer_commande("CMD-02"))

    assert file.position("CMD-01") == 1
    assert file.position("CMD-02") == 2


def test_file_commandes_position_inconnue():
    file = FileCommandes()

    with pytest.raises(KeyError):
        file.position("CMD-99")


def test_file_commandes_prochaine_vide():
    file = FileCommandes()

    with pytest.raises(FileVide):
        file.prochaine()


# --------------------------------------------------
# 4. Tests des actions et de l'historique
# --------------------------------------------------

class FauxPanier:
    """Petit panier simplifié pour tester les actions."""

    def __init__(self):
        self.quantites = {}

    def quantite_de(self, produit):
        return self.quantites.get(produit.sku, 0)

    def ajouter(self, produit, quantite=1):
        sku = produit.sku
        self.quantites[sku] = self.quantite_de(produit) + quantite

    def retirer(self, produit, quantite=None):
        sku = produit.sku

        if sku not in self.quantites:
            raise KeyError(sku)

        if quantite is None or quantite >= self.quantites[sku]:
            del self.quantites[sku]
        else:
            self.quantites[sku] -= quantite

    def changer_quantite(self, produit, quantite):
        if produit.sku not in self.quantites:
            raise KeyError(produit.sku)

        self.quantites[produit.sku] = quantite


def creer_produit(sku="ART-01"):
    return SimpleNamespace(
        sku=sku,
        cooperative=None
    )


def test_ajouter_article():
    panier = FauxPanier()
    produit = creer_produit()

    action = AjouterArticle(panier, produit, 2)
    action.executer()

    assert panier.quantite_de(produit) == 2


def test_annuler_ajout_article():
    panier = FauxPanier()
    produit = creer_produit()

    action = AjouterArticle(panier, produit, 2)
    action.executer()
    action.annuler()

    assert panier.quantite_de(produit) == 0


def test_retirer_article_et_annuler():
    panier = FauxPanier()
    produit = creer_produit()
    panier.ajouter(produit, 3)

    action = RetirerArticle(panier, produit)
    action.executer()

    assert panier.quantite_de(produit) == 0

    action.annuler()

    assert panier.quantite_de(produit) == 3


def test_retirer_article_absent():
    panier = FauxPanier()
    produit = creer_produit()

    action = RetirerArticle(panier, produit)

    with pytest.raises(KeyError):
        action.executer()


def test_changer_quantite_et_annuler():
    panier = FauxPanier()
    produit = creer_produit()
    panier.ajouter(produit, 2)

    action = ChangerQuantite(panier, produit, 5)
    action.executer()

    assert panier.quantite_de(produit) == 5

    action.annuler()

    assert panier.quantite_de(produit) == 2


def test_historique_annuler():
    panier = FauxPanier()
    produit = creer_produit()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 2))

    assert panier.quantite_de(produit) == 2
    assert historique.peut_annuler()

    historique.annuler()

    assert panier.quantite_de(produit) == 0
    assert historique.peut_retablir()


def test_historique_retablir():
    panier = FauxPanier()
    produit = creer_produit()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 2))
    historique.annuler()
    historique.retablir()

    assert panier.quantite_de(produit) == 2
    assert historique.peut_annuler()


def test_nouvelle_action_efface_redo():
    panier = FauxPanier()
    produit = creer_produit()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 1))
    historique.annuler()

    assert historique.peut_retablir()

    historique.executer(AjouterArticle(panier, produit, 2))

    assert not historique.peut_retablir()


def test_annuler_historique_vide():
    historique = Historique()

    historique.annuler()

    assert not historique.peut_annuler()


def test_retablir_historique_vide():
    historique = Historique()

    historique.retablir()

    assert not historique.peut_retablir()


# --------------------------------------------------
# 5. Tests du catalogue
# --------------------------------------------------

def test_catalogue_ajouter_et_trouver():
    catalogue = Catalogue()
    produit = creer_produit()

    catalogue.ajouter(produit)

    assert catalogue.trouver("ART-01") is produit
    assert len(catalogue) == 1


def test_catalogue_refuse_sku_duplique():
    catalogue = Catalogue()

    catalogue.ajouter(creer_produit())

    with pytest.raises(ValueError):
        catalogue.ajouter(creer_produit())


def test_catalogue_trouver_sku_inconnu():
    catalogue = Catalogue()

    with pytest.raises(KeyError):
        catalogue.trouver("ART-99")


def test_catalogue_recherche_lineaire():
    catalogue = Catalogue()
    p1 = creer_produit("ART-01")
    p2 = creer_produit("ART-02")

    catalogue.ajouter(p1)
    catalogue.ajouter(p2)

    assert catalogue.rechercher_lineaire("ART-02") is p2


def test_catalogue_retirer():
    catalogue = Catalogue()
    produit = creer_produit()

    catalogue.ajouter(produit)
    resultat = catalogue.retirer("ART-01")

    assert resultat is produit
    assert len(catalogue) == 0
    assert "ART-01" not in catalogue


def test_catalogue_contient():
    catalogue = Catalogue()
    catalogue.ajouter(creer_produit())

    assert "ART-01" in catalogue
    assert "ART-99" not in catalogue


def test_catalogue_iteration():
    catalogue = Catalogue()
    p1 = creer_produit("ART-01")
    p2 = creer_produit("ART-02")

    catalogue.ajouter(p1)
    catalogue.ajouter(p2)

    assert list(catalogue) == [p1, p2]


def test_catalogue_par_cooperative():
    catalogue = Catalogue()
    cooperative = Cooperative("Atlas", "Béni Mellal")

    p1 = SimpleNamespace(sku="ART-01", cooperative=cooperative)
    p2 = SimpleNamespace(sku="ART-02", cooperative=cooperative)

    catalogue.ajouter(p1)
    catalogue.ajouter(p2)

    assert catalogue.par_cooperative("Atlas") == (p1, p2)
    assert catalogue.par_cooperative("Rif") == ()


# --------------------------------------------------
# 6. Tests de l'optimisation de Cooperative
# --------------------------------------------------

def test_cooperative_publier_et_index_skus():
    cooperative = Cooperative("Atlas", "Béni Mellal")
    produit = SimpleNamespace(
        sku="ART-01",
        cooperative=cooperative,
    )

    cooperative.publier(produit)

    assert produit in cooperative.produits
    assert "ART-01" in cooperative._skus


def test_cooperative_refuse_sku_duplique():
    cooperative = Cooperative("Atlas", "Béni Mellal")

    p1 = SimpleNamespace(sku="ART-01", cooperative=cooperative)
    p2 = SimpleNamespace(sku="ART-01", cooperative=cooperative)

    cooperative.publier(p1)

    with pytest.raises(ValueError):
        cooperative.publier(p2)


def test_cooperative_refuse_produit_autre_cooperative():
    cooperative = Cooperative("Atlas", "Béni Mellal")
    autre = Cooperative("Rif", "Nador")

    produit = SimpleNamespace(
        sku="ART-01",
        cooperative=autre,
    )

    with pytest.raises(ValueError):
        cooperative.publier(produit)
