Exercice 1 : Encapsulation en Python
🎯 Objectif principal

Maîtriser l’encapsulation : attributs protégés + privés, propriété @property, validation.

🔵 Étape 1 — Créer la structure du projet

Créer un dossier :

exercice_encapsulation/


Créer les fichiers :

compte_bancaire.py

main.py

🔵 Étape 2 — Implémenter la classe CompteBancaire
1. Définir les attributs :

_titulaire → protégé

__solde → privé

2. Ajouter les méthodes :

deposer(montant)

retirer(montant)

Avec validations :

✔ montant > 0
✔ solde suffisant

3. Ajouter la propriété :
@property
def solde(self):
    return self.__solde


Lecture seule (pas de setter !).

4. Ajouter __str__

Pour afficher automatiquement les infos.

🔵 Étape 3 — Tester dans main.py

Créer un compte

Faire des dépôts / retraits

Afficher le compte

Tester modification du solde (doit générer une erreur)


🟦  Exercice 2 : Association entre classes (Composition)
🎯 Objectif principal

Comprendre la relation "a un" entre classes, sans héritage.

🔵 Étape 1 — Créer la structure du projet

Créer un dossier :

exercice2_composition/


Créer les fichiers :

compte_bancaire.py

client.py

main.py

🔵 Étape 2 — Implémenter CompteBancaire
1. Attribut privé :

__solde

2. Méthodes :

deposer()

retirer()

get_solde()

3. (Extension possible)

identifiant unique

historique des opérations

🔵 Étape 3 — Implémenter Client (composition)
Client possède un compte :
self.compte = CompteBancaire()

Méthodes :

afficher() → afficher nom + solde

(Extension)

Posséder plusieurs comptes →

self.comptes = []

🔵 Étape 4 — Tester dans main.py

Créer un client

Faire un dépôt / retrait sur son compte

Afficher le client

Tester le lien d’association