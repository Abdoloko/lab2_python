from compte_bancaire import CompteBancaire

class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_interet=0.02):
        super().__init__(titulaire, solde_initial)
        self._taux_interet = taux_interet    # 2% par défaut

    def calculer_interet(self):
        interet = self.solde * self._taux_interet
        self.deposer(interet)
        return interet

    def __str__(self):
        return f"[Épargne] Titulaire : {self._titulaire}, Solde : {self.solde} €, Taux : {self._taux_interet*100}%"
