
# Conception — TP3 SoukConnect

## 1. Hiérarchie des produits

La classe `Produit` est une classe abstraite.
Elle définit les caractéristiques communes aux produits :
SKU, nom et prix.

Trois classes concrètes héritent de `Produit` :

- `ProduitEnStock` : produit disponible en stock.
- `ProduitSurMesure` : produit fabriqué à la demande.
- `ProduitNumerique` : produit numérique sans livraison physique.

```text
                 Produit (ABC)
                      |
          +-----------+-----------+
          |           |           |
    ProduitEnStock  ProduitSurMesure  ProduitNumerique
```

Chaque type possède son propre comportement concernant
la disponibilité, le poids et le délai de livraison.

## 2. Hiérarchie des moyens de paiement

`MoyenPaiement` est une classe abstraite qui définit
la méthode commune `payer(montant)`.

Les quatre moyens de paiement sont :

- `PaiementCarte`
- `PaiementVirement`
- `PaiementLivraison`
- `PaiementMobile`

```text
              MoyenPaiement (ABC)
                      |
          +-----------+-----------+
          |           |           |
    PaiementCarte  PaiementVirement  PaiementLivraison
                                      |
                                PaiementMobile
```

Les quatre classes héritent directement de `MoyenPaiement`.
Elles implémentent chacune leur propre méthode `payer()`.

La passerelle bancaire est injectée dans `PaiementCarte`
grâce au contrat `PasserelleBancaire` (Protocol).

## 3. Stratégie de remise

Le projet utilise le pattern Strategy.

`PolitiqueRemise` est un Protocol qui définit la méthode
`appliquer(montant)`.

Trois stratégies sont disponibles :

- `SansRemise` : aucune réduction.
- `RemiseRamadan` : réduction de 15 %.
- `RemisePro` : réduction de 10 %.

```text
             PolitiqueRemise (Protocol)
                       |
          +------------+------------+
          |            |            |
     SansRemise  RemiseRamadan  RemisePro
```

La commande reçoit une politique de remise.
Elle peut donc appliquer différentes réductions
sans modifier la classe `Commande`.

## 4. Polymorphisme dans Commande

La classe `Commande` utilise le polymorphisme à deux niveaux :

- Pour le paiement, elle accepte n'importe quel objet
  respectant le contrat `MoyenPaiement`.
- Pour les réductions, elle accepte n'importe quel objet
  respectant le contrat `PolitiqueRemise`.

La commande ne dépend donc pas d'une implémentation
particulière de paiement ou de remise.

## 5. Calcul de livraison

La commande calcule :

- Le poids total des produits.
- Les frais de livraison.
- Le délai de livraison maximal parmi les produits.

Les produits numériques ont un poids nul et ne nécessitent
pas de livraison physique.

Les montants financiers utilisent la classe `Montant`.
Le type `Decimal` est utilisé pour les calculs de poids.

## 6. Gestion des erreurs

Les erreurs métier sont regroupées dans `exceptions.py`.

Exemples :

- `StockInsuffisant`
- `QuantiteInvalide`
- `PanierVide`
- `TransitionInterdite`
- `PaiementRefuse`

Elles permettent de représenter clairement les problèmes
rencontrés pendant l'utilisation de l'application.
