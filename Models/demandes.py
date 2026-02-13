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

# creer un ticket
def creer_ticket(id_utilisateur):
    conn = get_connection()
    if conn is None:
        return

    while True:
        titre = input("Titre du Ticket : ").strip()

        if len(titre) < 3:
            print("Le titre doit contenir au moins 3 caractères")
            continue

        if titre.isdigit():
            print("Le titre ne peut pas contenir uniquement des chiffres")
            continue 

        break

    description = input("Description : ").strip()

    while True:
        print("\nNiveau d'urgence :")
        print('1: ELEVÉE')
        print('2: MOYENNE')
        print('3: FAIBLE')

        choix=input('\nchoisissez un niveau : ')

        if choix.isnumeric():
            choix = int(choix)
            match choix:
                case 1:
                    niveau_urgence = 'elevee'
                    break
                case 2:
                    niveau_urgence = 'moyenne'
                    break
                case 2:
                    niveau_urgence = 'faible'
                    break
                case _:
                    print('Choix invalide')
        else:
            print('Vous devez saisir un chiffre (1, 2 ou 3)')
    
    try:
        cursor = conn.cursor()
        query = """
        INSERT INTO demandes(id_utilisateur, titre, description, niveau_urgence) 
        VALUES(%s, %s, %s, %s)
        """
        cursor.execute(query, (id_utilisateur, titre, description, niveau_urgence))
        conn.commit()
        print("\nDemande de ticket effectuée avec succès.")

    except Exception as e:
        print("Erreur lors de la création de la demande.", e)
    finally:
        cursor.close()
        conn.close()

# Afficher les tickets
def afficher_tickets(user):
   
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel not in ["admin", "staff"]:
        print("Vos droits ont été modifiés. Accès refusé.")
        return
    
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT 
            u.prenom,
            u.nom,
            d.id_demande,
            d.titre,
            d.description,
            d.niveau_urgence,
            d.etat,
            d.date_demande
        FROM demandes d
        JOIN utilisateurs u ON d.id_utilisateur = u.id_utilisateur
        ORDER BY d.date_demande DESC
        """
        cursor.execute(query)
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- LISTE DES TICKETS -----------:")
        for demande in liste_demandes:
        
            print(f"""
                ID: {demande['id_demande']}
                Créer par: {demande['prenom']} {demande['nom']}
                Titre: {demande['titre']}
                Description: {demande['description']}
                Niveau d'urgence: {demande['niveau_urgence']}
                Etat: {demande['etat']}
                Date: {demande['date_demande']}
            """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()

# Afficher mes tickets
def afficher_mes_tickets(user_id):
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT * FROM demandes WHERE id_utilisateur = %s
        ORDER BY date_demande DESC
        """
        cursor.execute(query, (user_id,))
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- MES TICKETS -----------:")
        for demande in liste_demandes:
        
            print(f"""
                ID: {demande['id_demande']}
                Titre: {demande['titre']}
                Description: {demande['description']}
                Niveau d'urgence: {demande['niveau_urgence']}
                Etat: {demande['etat']}
                Date: {demande['date_demande']}
            """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()

# Afficher mes tickets en attente
def afficher_mes_tickets_en_ettente(user_id):
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT * FROM demandes WHERE id_utilisateur = %s AND etat = 'En attente'
        ORDER BY date_demande DESC
        """
        cursor.execute(query, (user_id,))
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- MES TICKETS EN ATTENTE -----------:")
        for demande in liste_demandes:
        
            print(f"""
                Titre: {demande['titre']}
                Description: {demande['description']}
                Niveau d'urgence: {demande['niveau_urgence']}
                Etat: {demande['etat']}
                Date: {demande['date_demande']}
            """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()

# Afficher mes tickets resolus
def afficher_mes_tickets_resolus(user_id):
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT * FROM demandes WHERE id_utilisateur = %s AND etat = 'Résolu'
        ORDER BY date_demande DESC
        """
        cursor.execute(query, (user_id,))
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- MES TICKETS RESOLUS -----------:")
        for demande in liste_demandes:
        
            print(f"""
                    Titre: {demande['titre']}
                    Description: {demande['description']}
                    Niveau d'urgence: {demande['niveau_urgence']}
                    Etat: {demande['etat']}
                    Date: {demande['date_demande']}
                """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()

# Afficher les tickets par urgence
def afficher_tickets_urgence(user):
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel not in ["admin", "staff"]:
        print("Vos droits ont été modifiés. Accès refusé.")
        return
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
         SELECT 
            u.prenom,
            u.nom,
            d.id_demande,
            d.titre,
            d.description,
            d.niveau_urgence,
            d.etat,
            d.date_demande
        FROM demandes d
        JOIN utilisateurs u ON d.id_utilisateur = u.id_utilisateur
        WHERE d.niveau_urgence = 'elevee'
        ORDER BY d.date_demande DESC
        """
        cursor.execute(query)
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- LES TICKETS EN URGENCE -----------:")
        for demande in liste_demandes:
        
            print(f"""
                Créer par: {demande['prenom']} {demande['nom']}
                Titre: {demande['titre']}
                Description: {demande['description']}
                Niveau d'urgence: {demande['niveau_urgence']}
                Etat: {demande['etat']}
                Date: {demande['date_demande']}
            """)

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()

# Afficher les tickets en attente
def afficher_tickets_en_entente():
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        query = """
         SELECT 
            u.prenom,
            u.nom,
            d.id_demande,
            d.titre,
            d.description,
            d.niveau_urgence,
            d.etat,
            d.date_demande
        FROM demandes d
        JOIN utilisateurs u ON d.id_utilisateur = u.id_utilisateur
        WHERE d.etat = 'En attente'
        ORDER BY d.date_demande DESC
        """
        cursor.execute(query)
        liste_demandes = cursor.fetchall()

        if not liste_demandes:
            print("\nAucune demande trouvée.")
            return []
        
        print("\n--------- LES TICKETS EN URGENCE -----------:")
        for demande in liste_demandes:
        
            print(f"""
                Créer par: {demande['prenom']} {demande['nom']}
                Titre: {demande['titre']}
                Description: {demande['description']}
                Niveau d'urgence: {demande['niveau_urgence']}
                Etat: {demande['etat']}
                Date: {demande['date_demande']}
            """)
            
            print("")

    except Exception as e:
        print("Erreur lors de recuperation de la liste des demandes", e)
    finally:
        cursor.close()
        conn.close()


def modifier_statut_ticket(user):
    # Vérification du rôle

    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel not in ['admin', 'staff']:
        print("Vos droits ont été modifiés. Accès refusé.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    afficher_tickets(user)

    try:
        id_demande = input("ID du ticket à modifier : ")

        
        print("1- En attente")
        print("2- En cours")
        print("3- Résolu")

        choix = input("Nouveau statut : ")

        mapping = {
            "1": "En attente",
            "2": "En cours",
            "3": "Résolu"
        }

        if choix not in mapping:
            print("Choix invalide.")
            return

        nouveau_statut = mapping[choix]

        query = """
        UPDATE demandes
        SET etat = %s
        WHERE id_demande = %s
        AND etat != 'Résolu'
        """

        cursor.execute(query, (nouveau_statut, id_demande))
        conn.commit()

        if cursor.rowcount == 0:
            print("Ticket introuvable ou non modifiable.")
        else:
            print("Statut modifié avec succès.")

    except Exception as e:
        print("Erreur :", e)

    finally:
        cursor.close()
        conn.close()

# Supprimer un ticket
def supprimer_ticket(user):
    # Vérification du rôle
    role_actuel = get_user_role(user["id_utilisateur"])

    if role_actuel != "admin":
        print("Vos droits ont été modifiés. Accès refusé.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    afficher_tickets(user)

    try:
        id_demande = input("ID du ticket à supprimer : ")

        query = """
        DELETE FROM demandes WHERE id_demande = %s
        """

        cursor.execute(query, (id_demande,))
        conn.commit()

        if cursor.rowcount == 0:
            print("Ticket introuvable ou suppression impossible.")
        else:
            print("Ticket supprimé avec succès.")

    except Exception as e:
        print("Erreur :", e)

    finally:
        cursor.close()
        conn.close()

