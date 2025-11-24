import uuid
from datetime import datetime

class CompteBancaire:
    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial
        self.id = str(uuid.uuid4())[:8]      # identifiant court
        self._operations = []                # historique des opérations

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(
                (datetime.now(), f"Dépôt : +{montant} €")
            )
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(
                (datetime.now(), f"Retrait : -{montant} €")
            )
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def get_operations(self):
        return self._operations
