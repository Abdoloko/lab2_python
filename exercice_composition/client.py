from compte_bancaire import CompteBancaire

class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []   # possibilité d'ajouter plusieurs comptes

    def ajouter_compte(self, solde_initial=0.0):
        compte = CompteBancaire(solde_initial)
        self.comptes.append(compte)
        return compte

    def afficher(self):
        print(f"Client : {self.nom}")
        for i, compte in enumerate(self.comptes, 1):
            print(f"  Compte {i} (ID: {compte.id}) - Solde : {compte.get_solde()}€")
