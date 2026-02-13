import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="", # votre hote
            user="", # votre nom utilisateur base de données
            password="", # Votre mot de passe de votre base de données
            database="" # ecrire ici le nom de la base
        )
        return conn
    except Error as e:
        print("Erreur de connexion à la base de données:", e)
        return None