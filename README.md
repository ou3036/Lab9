# Lab9
Lab9 :  Mini-projet

Présentation du projet

Réalisation d'un mini-projet en Python qui exploite la programmation orientée objet et l’accès à la base de données pour gérer des entités métiers. L’activité permet de comparer l’utilisation de SQLite (base embarquée) et MySQL (base distante).

Objectifs du projet

Utiliser la programmation orientée objet en Python.

Créer et manipuler des classes.

Établir une connexion avec SQLite et MySQL.

Effectuer des opérations .

Manipuler des requêtes SQL.

Gérer les erreurs de connexion et les erreurs de saisie.

Résultats d'exécution

Après l'exécution du programme avec la commande :

python main.py

Le résultat obtenu présente :

Choisissez votre base de données :
1. SQLite
2. MySQL
Votre choix : 1

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 1
Nom du produit : 54
Prix du produit : 678
Produit ajouté avec succès.

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 2
Nom du client : saso
Email du client : skoa@gmail.com
Client ajouté avec succès.

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 3

 Liste des produits 
Produit : 1 | 23 | 678.0 DH
Produit : 2 | 34 | 344.0 DH
Produit : 3 | 36 | 897.0 DH
Produit : 4 | 22 | 17.0 DH
Produit : 5 | 23 | 233.0 DH
Produit : 6 | 54 | 678.0 DH

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 4

 Liste des clients 
Client : 1 | 34 | 2fdff@gmail.com
Client : 2 | 34 | dff@gamil.com
Client : 3 | 25 | amina@gmail.com
Client : 4 | 76 | asso@gmail.com
Client : 5 | yyyys | dfiop2
Client : 6 | mamo | ckl@gmail.com
Client : 7 | saso | skoa@gmail.com

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 5
Email à rechercher : skoa@gmail.com
Client : 7 | saso | skoa@gmail.com

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 6
ID du produit : 4
Nouveau prix : 987
Prix modifié avec succès.

 GESTION BOUTIQUE 
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
Votre choix : 0
Fermeture du programme.

Fichiers du projet

models.py

sqlite_dao.py

mysql_dao.py

main.py

