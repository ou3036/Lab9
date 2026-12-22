
import mysql.connector
from models import Produit, Client


class MySQLDAO:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="VOTRE_MOT_DE_PASSE",
            database="boutique"
        )
        self.creer_tables()

    def creer_tables(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                prix FLOAT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                email VARCHAR(150) UNIQUE NOT NULL
            )
        """)

        self.conn.commit()

    def ajouter_produit(self, produit):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix)
        )
        self.conn.commit()
        print("Produit ajouté avec succès.")

    def ajouter_client(self, client):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO clients (nom, email) VALUES (%s, %s)",
            (client.nom, client.email)
        )
        self.conn.commit()
        print("Client ajouté avec succès.")

    def lister_produits(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM produits")
        return [Produit(*ligne) for ligne in cursor.fetchall()]

    def lister_clients(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clients")
        return [Client(*ligne) for ligne in cursor.fetchall()]

    def rechercher_client(self, email):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM clients WHERE email = %s",
            (email,)
        )
        ligne = cursor.fetchone()

        if ligne:
            return Client(*ligne)
        return None

    def modifier_prix(self, id_produit, nouveau_prix):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE produits SET prix = %s WHERE id = %s",
            (nouveau_prix, id_produit)
        )
        self.conn.commit()

        if cursor.rowcount > 0:
            print("Prix modifié avec succès.")
        else:
            print("Produit introuvable.")

    def fermer(self):
        self.conn.close()
