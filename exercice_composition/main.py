from client.py import Client

if __name__ == "__main__":
    cli = Client("Yassir")
    compte1 = cli.ajouter_compte()     # solde 0 par défaut

    compte1.deposer(300)
    compte1.retirer(50)

    cli.afficher()

    # Affichage du relevé d'opérations
    print("\nHistorique des opérations :")
    for date, op in compte1.get_operations():
        print(date.strftime("%Y-%m-%d %H:%M:%S"), "-", op)
