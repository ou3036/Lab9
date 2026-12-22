
from models import Produit, Client
from sqlite_dao import SQLiteDAO


def menu():

    print("\n GESTION BOUTIQUE ")
    print("1. Ajouter un produit")
    print("2. Ajouter un client")
    print("3. Lister les produits")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("0. Quitter")


def main():

    print("Choisissez votre base de données :")
    print("1. SQLite")
    print("2. MySQL")

    choix = input("Votre choix : ")

    try:
        if choix == "1":
            dao = SQLiteDAO()

        elif choix == "2":
            from mysql_dao import MySQLDAO
            dao = MySQLDAO()

        else:
            print("Choix invalide.")
            return

        while True:

            menu()
            choix = input("Votre choix : ")

            try:
                if choix == "1":
                    nom = input("Nom du produit : ")
                    prix = float(input("Prix du produit : "))

                    produit = Produit(None, nom, prix)
                    dao.ajouter_produit(produit)

                elif choix == "2":
                    nom = input("Nom du client : ")
                    email = input("Email du client : ")

                    client = Client(None, nom, email)
                    dao.ajouter_client(client)

                elif choix == "3":
                    produits = dao.lister_produits()

                    print("\n Liste des produits ")
                    for produit in produits:
                        print(produit)

                elif choix == "4":
                    clients = dao.lister_clients()

                    print("\n Liste des clients ")
                    for client in clients:
                        print(client)

                elif choix == "5":
                    email = input("Email à rechercher : ")
                    client = dao.rechercher_client(email)

                    if client:
                        print(client)
                    else:
                        print("Client introuvable.")

                elif choix == "6":
                    id_produit = int(input("ID du produit : "))
                    prix = float(input("Nouveau prix : "))

                    dao.modifier_prix(id_produit, prix)

                elif choix == "0":
                    print("Fermeture du programme.")
                    break

                else:
                    print("Choix invalide.")

            except (ValueError, Exception) as e:
                print("Erreur :", e)

        dao.fermer()

    except Exception as e:
        print("Erreur de connexion à la base de données :", e)


if __name__ == "__main__":
    main()
