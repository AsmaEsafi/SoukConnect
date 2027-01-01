# Journal IA

**Règle d'or :** je dois pouvoir expliquer chaque ligne que je commite.

Une entrée par usage en zone orange (et par usage notable en zone verte).

---

## TP1 — 15/12/2026

### Utilisation 1 — Zone verte
- **Outil :** Assistant de l'établissement
- **Prompt :** « Explique la différence entre git add et git commit »
- **Gardé :** L'explication des zones.
- **Modifié ou rejeté :** Rien. L'explication a été confirmée par le chapitre 2 de Pro Git.
- **Vérifié par :** Lecture de la documentation.

---

## TP2 — 28/12/2026

### Utilisation 1 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Explique le rôle des classes Client, Produit et Cooperative en Python POO »
- **Gardé :** Les explications sur les responsabilités des classes.
- **Modifié ou rejeté :** Les explications ont été adaptées à la structure de SoukConnect.
- **Vérifié par :** Lecture du code et compréhension des classes.

### Utilisation 2 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Explique les propriétés, l'encapsulation, __eq__ et __hash__ en Python »
- **Gardé :** Les explications et les exemples simples.
- **Modifié ou rejeté :** Les explications ont été adaptées à notre projet.
- **Vérifié par :** Vérification avec le code et les tests.

### Utilisation 3 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à comprendre et compléter la classe Panier »
- **Gardé :** La logique d'ajout, de retrait et de modification des quantités.
- **Modifié ou rejeté :** Le code a été adapté aux classes et méthodes du projet.
- **Vérifié par :** Exécution de pytest.

### Utilisation 4 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Explique la création d'une commande, la réservation du stock et les transitions de statut »
- **Gardé :** Le principe de réservation tout ou rien et la gestion des statuts.
- **Modifié ou rejeté :** Conservation de la conception demandée par le professeur.
- **Vérifié par :** Lecture du code et compréhension des scénarios.

### Utilisation 5 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Modélise les produits et les paiements de SoukConnect en Python orienté objet »
- **Gardé :** Les critères d'analyse d'une bonne conception POO.
- **Modifié ou rejeté :** Rejet des conceptions inutilement complexes : héritage profond, classe fourre-tout, getters/setters inutiles, `if isinstance()` et prix en `float`.
- **Vérifié par :** Analyse critique et comparaison avec notre modèle.

---

## TP3 — 28/12/2026

### Utilisation 1 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à implémenter une hiérarchie de produits avec une classe abstraite et plusieurs types de produits. »
- **Gardé :** Les principes d'héritage, de classe abstraite et de polymorphisme.
- **Modifié ou rejeté :** Adaptation des classes à la structure existante de SoukConnect et conservation de l'objet `Montant` pour les prix.
- **Vérifié par :** Lecture du code et exécution des tests de la hiérarchie.

### Utilisation 2 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à implémenter les moyens de paiement avec une classe abstraite, un Protocol et plusieurs méthodes de paiement. »
- **Gardé :** Le contrat commun `MoyenPaiement`, le Protocol `PasserelleBancaire` et les différentes implémentations de paiement.
- **Modifié ou rejeté :** Adaptation des classes aux exceptions et à l'objet `Montant` déjà présents dans le projet.
- **Vérifié par :** Tests des paiements, validation des numéros de carte et vérification des reçus.

### Utilisation 3 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Implémente le pattern Strategy pour gérer différentes politiques de remise dans SoukConnect. »
- **Gardé :** Le Protocol `PolitiqueRemise` et les stratégies `SansRemise`, `RemiseRamadan` et `RemisePro`.
- **Modifié ou rejeté :** Utilisation de `Decimal` pour les taux de remise et conservation de `Montant` pour les valeurs financières.
- **Vérifié par :** Création de tests pour vérifier les pourcentages et les résultats des remises.

### Utilisation 4 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à adapter Commande pour utiliser le polymorphisme, les politiques de remise et les différents moyens de paiement. »
- **Gardé :** L'utilisation des contrats communs pour le paiement et les remises, ainsi que les calculs de livraison.
- **Modifié ou rejeté :** Conservation du cycle de vie existant de la commande et adaptation des calculs à `Montant` et `Decimal`.
- **Vérifié par :** Exécution des tests de commande et des tests de la hiérarchie.

### Utilisation 5 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à comprendre les erreurs de pytest et les avertissements de Ruff dans mon projet. »
- **Gardé :** Les explications des erreurs, des imports et des conventions de nommage des exceptions.
- **Modifié ou rejeté :** Correction des appels à `payer()` pour fournir un moyen de paiement, adaptation du scénario de démonstration et conservation des anciens noms d'exceptions grâce à des alias pour assurer la compatibilité.
- **Vérifié par :** Relance de `pytest` et de `ruff check .` après les corrections.

### Utilisation 6 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à rédiger la documentation de conception de la hiérarchie des produits, des paiements et des stratégies de remise. »
- **Gardé :** La structure de la documentation et les explications des relations entre les classes.
- **Modifié ou rejeté :** Adaptation du contenu à l'architecture réellement présente dans le projet.
- **Vérifié par :** Comparaison de la documentation avec les classes et les Protocols du code.

---

## TP4 — 31/12/2026

### Utilisation 1 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à implémenter les structures linéaires Pile et File dans mon projet SoukConnect. »
- **Gardé :** Les principes de fonctionnement LIFO pour la pile et FIFO pour la file.
- **Modifié ou rejeté :** Adaptation des classes `Pile` et `FileChainee` à l'architecture existante du projet.
- **Vérifié par :** Lecture du code et création de tests unitaires.

### Utilisation 2 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à implémenter une file de commandes et un historique permettant d'annuler et de rétablir les actions du panier. »
- **Gardé :** Le principe FIFO pour le traitement des commandes et l'utilisation d'un historique pour gérer les actions.
- **Modifié ou rejeté :** Adaptation de la logique aux classes et aux méthodes déjà présentes dans SoukConnect.
- **Vérifié par :** Tests des opérations d'ajout, de retrait, d'annulation et de rétablissement.

### Utilisation 3 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à concevoir un catalogue de produits avec des structures de données adaptées à la recherche et à l'organisation des produits. »
- **Gardé :** Les principes d'indexation par SKU, de recherche et d'organisation des produits par coopérative.
- **Modifié ou rejeté :** Adaptation du catalogue aux classes `Produit` et `Cooperative` du projet.
- **Vérifié par :** Tests unitaires du catalogue et vérification des recherches.

### Utilisation 4 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à comprendre les erreurs de pytest et à corriger les problèmes de compatibilité dans mes tests. »
- **Gardé :** Les explications sur les erreurs liées aux objets de test et aux attributs manquants.
- **Modifié ou rejeté :** Adaptation des données de test pour respecter les attributs attendus par le catalogue, notamment `cooperative`.
- **Vérifié par :** Relance de pytest et de Ruff.

### Utilisation 5 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à préparer les mesures de performance du TP4 et à organiser les scripts de mesure. »
- **Gardé :** La séparation entre les outils de mesure et le script de benchmark.
- **Modifié ou rejeté :** Adaptation des fichiers `mesure_tp4.py` et `outils_mesure.py` aux structures de SoukConnect.
- **Vérifié par :** Exécution des scripts et vérification des résultats.

---

## TP5 — 01/01/2027

### Utilisation 1 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à créer un script Python pour mesurer et comparer les performances d'un filtre linéaire, d'un arbre binaire de recherche et d'une liste triée avec bisect. »
- **Gardé :** La structure du benchmark, les mesures de temps d'exécution et la génération des résultats CSV et du graphique.
- **Modifié ou rejeté :** Adaptation du script aux classes, aux objets `Montant` et à la structure réelle de SoukConnect.
- **Vérifié par :** Exécution du script et vérification des fichiers générés.

### Utilisation 2 — Zone verte
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Explique les résultats du benchmark et aide-moi à comprendre les différences entre les performances des structures de données. »
- **Gardé :** Les explications sur les complexités, la hauteur de l'arbre et les différences entre les temps mesurés.
- **Modifié ou rejeté :** Adaptation des explications aux résultats réellement obtenus.
- **Vérifié par :** Comparaison avec les résultats du benchmark.

### Utilisation 3 — Zone orange
- **Outil :** ChatGPT (GPT-6)
- **Prompt :** « Aide-moi à rédiger l'analyse des résultats du TP5 et à choisir une structure de données adaptée à la recherche de produits par fourchette de prix. »
- **Gardé :** La comparaison entre les prédictions et les mesures ainsi que l'analyse des avantages et limites des structures.
- **Modifié ou rejeté :** Adaptation du texte aux résultats réels et au contexte de SoukConnect.
- **Vérifié par :** Vérification avec le tableau des mesures, le CSV et le graphique.