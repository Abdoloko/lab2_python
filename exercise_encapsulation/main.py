from compte_bancaire import CompteBancaire
from compte_epargne import CompteEpargne

if __name__ == "__main__":
    compte = CompteBancaire("Ali", 1000)
    compte.deposer(200)
    compte.retirer(150)

    print(compte)
    print("Solde accessible (lecture) :", compte.solde)

    print("\nHistorique des opérations :")
    for op in compte.operations:
        print(" -", op)

    # Test compte épargne
    print("\n=== Compte Épargne ===")
    ce = CompteEpargne("Ali", 2000, taux_interet=0.03)
    print("Intérêt ajouté :", ce.calculer_interet())
    print(ce)

    # Tentative de modification directe
    print("\n--- Test sécurité ---")
    try:
        compte.solde = 500
    except AttributeError as e:
        print("Erreur :", e)
