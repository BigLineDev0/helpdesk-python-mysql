from database.db_connexion import get_connection

import getpass

import bcrypt

# Crypter le mot de passe
def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

# verifier le cryptage du mot de passe
def check_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed.encode())

# Fonction pour se connecter
def login():
    conn = get_connection()
    if conn is None:
        return
    
    cursor = conn.cursor(dictionary=True)

    email = input("\nEmail : ").strip()
    password = input("Mot de passe : ").strip()

    try:
        cursor.execute(
            "SELECT id_utilisateur, prenom, nom, role, password FROM utilisateurs WHERE email = %s",
            (email,)
        )
        user = cursor.fetchone()
    
        if user and check_password(password, user["password"]):
            if user:
                print(f"\nBienvenue {user['prenom']} {user['nom']} - Role : {user['role']}")

                return user 
            
        else:
            print("\nEmail ou Mot de passe incorrect. Réessayer")
            return None
    except Exception as e:
        print("Erreur de la connexion :", e)

    finally:
        cursor.close()
        conn.close()

# inscrire un nouvel utilisateur
def inscription():
    conn = get_connection()
    if conn is None:
        return

    while True:
        prenom = input("Prénom : ").strip()

        if len(prenom) == 0:
            print("Le Prénom ne doit pas etre vide")
            continue

        if prenom.isdigit():
            print("Le prénom ne peut pas contenir uniquement des chiffres")
            continue 

        break

    while True:
        nom = input("Nom : ").strip()

        if len(nom) == 0:
            print("Le nom ne doit pas etre vide")
            continue

        if nom.isdigit():
            print("Le nom ne peut pas contenir uniquement des chiffres")
            continue 

        break
    
    while True:
        email=input("Email : ")
        if "@" in email and "." in email and " " not in email:
            break
        else:
            print("L'email saisi n'est pas valide")


    while True:
        password = input("Mot de passe : ")
    
        if len(password) < 8:
            print("Le mot de passe doit etre au mois 8 caractères")
        else:
            break

    password_hash = hash_password(password)
 

    try:
        cursor = conn.cursor()
        query = """
        INSERT INTO utilisateurs(prenom, nom, email, password) 
        VALUES(%s, %s, %s, %s)
        """
        cursor.execute(query, (prenom, nom, email, password_hash))
        conn.commit()
        print("\nUtilisateur inscrit avec succès.")
        return True

    except Exception as e:
        print("Erreur de l'inscription", e)
    finally:
        cursor.close()
        conn.close()