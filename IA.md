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