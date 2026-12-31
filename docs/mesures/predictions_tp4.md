
# Prédictions · TP4 

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |

| Annuler la dernière modification du panier | Pile (LIFO) | Empiler / dépiler | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Enfiler / défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (dict) | Recherche par clé | O(1)moyen |
| Retirer le premier élément d'une liste Python | Tableau dynamique (list) | pop(0) | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits,
elle prendra 100 unités pour 100 000 produits.


## Résultats des mesures

Les mesures ont été réalisées avec 1 000, 10 000 et 100 000 éléments.

### 1. Recherche d'un produit

La recherche dans une liste devient plus lente lorsque le nombre de produits augmente.

À 100 000 produits :
- Liste : 0.00204226 seconde.
- Dictionnaire : 0.00000048 seconde.

Le dictionnaire est beaucoup plus rapide grâce à la recherche par clé.

### 2. Suppression au début

La suppression avec `list.pop(0)` devient très coûteuse lorsque la liste grandit.

À 100 000 éléments :
- Liste : 11.60209107 secondes.
- Deque : 0.00408167 seconde.

La deque est donc beaucoup plus adaptée pour gérer une file FIFO.

### 3. Conclusion

Les résultats confirment nos prédictions théoriques :
- La recherche dans une liste est en O(n).
- La recherche dans un dictionnaire est en O(1) en moyenne.
- La suppression au début d'une liste est en O(n).
- La suppression au début d'une deque est en O(1).

