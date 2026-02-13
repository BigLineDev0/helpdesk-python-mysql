from database.db_connexion import get_connection

# recuperer le role de l'utilisateur connecté
def get_user_role(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT role FROM utilisateurs WHERE id_utilisateur = %s",
        (user_id,)
    )

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return result["role"]
    return None


# Afficher tous les  utilisateurs
def afficher_utilisateurs(user):
   
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel != "admin":
        print("Vos droits ont été modifiés. Accès refusé.")
        return
    
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT 
        id_utilisateur,
        prenom,
        nom,
        email,
        role,
        date_inscription
        FROM utilisateurs
        ORDER BY date_inscription DESC
        """
        cursor.execute(query)
        liste_utilisateurs = cursor.fetchall()

        if not liste_utilisateurs:
            print("\nAucun utilisateur trouvé.")
            return []
        
        print("\n--------- LISTE DES UTILISATEURS -----------:")
        for utilisateur in liste_utilisateurs:
        
            print(f"""
                ID: {utilisateur['id_utilisateur']}
                Utilisateur: {utilisateur['prenom']} {utilisateur['nom']}
                Email: {utilisateur['email']}
                Role: {utilisateur['role']}
                Date: {utilisateur['date_inscription']}
            """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des utilisateurs", e)
    finally:
        cursor.close()
        conn.close()

# Modifier le role d'un utilisateur

def modifier_role_utilisateur(user):
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel != "admin":
        print("Vos droits ont été modifiés. Accès refusé.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    afficher_utilisateurs(user)

    try:
        id__utilisateur = input("ID de l'utilisateur à modifier : ")

        print("1. Admin")
        print("2. Staff")
        print("3. Apprenant")

        choix= input("Nouveau role : ")

        roles = {
            "1" : "admin",
            "2" : "staff",
            "3" : "apprenant"
        }

        if choix not in roles:
            print("Choix role invalide.")

        nouveau_role = roles[choix]

        query = """
        UPDATE utilisateurs
        SET role = %s
        WHERE id_utilisateur = %s
        """
        cursor.execute(query, (nouveau_role, id__utilisateur))
        conn.commit()
        print("Role modifié avec succès.")


    except Exception as e:
        print("Erreur :", e)

    finally:
        cursor.close()
        conn.close()

# Supprimer un utilisateur
def supprimer_utilisateur(user):
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel != "admin":
        print("Vos droits ont été modifiés. Accès refusé.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    afficher_utilisateurs(user)

    try:
        id_utilisateur = input("ID de l'utilisateur à supprimer : ")

        cursor.execute("DELETE FROM utilisateurs WHERE id_utilisateur = %s", (id_utilisateur,))
        conn.commit()

        if cursor.rowcount == 0:
           print("Utilisateur introuvable ou sppreession impossible.")
        else:
           print("Utilisateur supprimé avec succès.")

    except Exception as e:
        print("Erreur :", e)

    finally:
        cursor.close()
        conn.close()

