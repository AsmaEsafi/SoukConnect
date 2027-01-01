## 1. Prédictions (écrites AVANT de lancer le script)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|-----------|--------------------|----------------------------------------------------------|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k) en moyenne | environ 1,7 unité |
| Liste triée + bisect | O(log n + k) | environ 1,7 unité |
| Construction de l'arbre avec des prix déjà triés | O(n²) | doubler n multiplie le temps par environ 4 |

## 1. Mesures : les vrais résultats obtenus avec le script.


| n | Hauteur de l'arbre | Filtre linéaire (ms) | Recherche arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 20 | 1.7894 | 0.0610 | 0.0151 |
| 10 000 | 20 | 30.8342 | 0.2259 | 0.0413 |
| 100 000 | 20 | 219.9831 | 0.2395 | 0.1335 |


## 3. Analyse et interprétation

Les résultats obtenus confirment globalement nos prédictions. Le filtre linéaire devient plus lent lorsque le nombre de produits augmente, car il doit parcourir toute la liste. Pour 100 000 produits, il prend environ 219,98 ms.

La recherche dans l'arbre binaire reste rapide grâce à sa hauteur limitée à 20 dans nos mesures. Le temps de recherche passe de 0,0610 ms pour 1 000 produits à 0,2395 ms pour 100 000 produits. La méthode utilisant une liste triée avec `bisect` donne les meilleurs temps dans notre benchmark, avec seulement 0,1335 ms pour 100 000 produits.

La construction de l'arbre avec des prix déjà triés produit un arbre dégénéré dont la hauteur est égale au nombre de produits. Son temps de construction augmente fortement : il passe de 111,14 ms pour 1 000 produits à 1 586,46 ms pour 4 000 produits. Cela confirme la complexité quadratique \(O(n^2)\).

Pour SoukConnect, nous recommandons une liste triée avec `bisect` pour rechercher les produits dont le prix est compris entre 100 et 300 DH. Cette solution est rapide dans nos mesures et simple à utiliser. Un arbre binaire peut également être intéressant, à condition d'utiliser un arbre équilibré pour éviter sa dégénérescence.