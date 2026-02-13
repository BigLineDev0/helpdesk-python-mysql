from Models.authentification import login, inscription
from Models.demandes import creer_ticket, afficher_tickets, afficher_mes_tickets, afficher_mes_tickets_en_ettente, afficher_mes_tickets_resolus, afficher_tickets_en_entente, afficher_tickets_urgence, modifier_statut_ticket, supprimer_ticket

from Models.utilisateurs import afficher_utilisateurs, modifier_role_utilisateur, supprimer_utilisateur
# Menu administrateur
def menu_admin(user):

    while True:
        print("\n------- MENU ADMIN ---------")
       
        print("1- Voir tous les tickets")
        print("2- Créer un ticket")
        print("3- Modifier statut d’un ticket")
        print("4- Supprimer un ticket")
        print("5- Voir tickets urgents")
        print("6- Voir tous les utilisateurs")
        print("7- Modifier rôle d’un utilisateur")
        print("8- Supprimer un utilisateur")
        print('0. Déconnexion')
        print("-" * 40)

        choix= input('\nFaites votre choix : ')
        if choix.isnumeric():
            choix=int(choix)
            match choix:
                case 1:
                    afficher_tickets(user)

                case 2:
                    creer_ticket(user['id_utilisateur'])

                case 3:
                    modifier_statut_ticket(user)
                
                case 4:
                    supprimer_ticket(user)

                case 5:
                    afficher_tickets_urgence(user)

                case 6: 
                    afficher_utilisateurs(user)

                case 7:
                    modifier_role_utilisateur(user)

                case 8:
                    supprimer_utilisateur(user)

                case 0:
                    print("Vou êtes déconnecté.")
                    break
                case _:
                    print('choix invalide')

        else:
            print('choix doit etre un chiffre')

# Menu staff
def menu_staff(user):

    while True:
      
        print("\n----- MENU STAFF -----")
        print("1- Voir tous les tickets")
        print("2- Voir tickets urgents")
        print("3- Modifier statut d’un ticket")
        print("4- Voir tickets en attente")
        print("0- Déconnexion")
        print("-" * 40)

        choix= input('\nFaites votre choix : ')

        if choix.isnumeric():
            choix=int(choix)
            match choix:
                case 1:
                    afficher_tickets(user)

                case 2:
                    afficher_tickets_urgence()

                case 3:
                    modifier_statut_ticket(user)
                
                case 4:
                    afficher_tickets_en_entente()
                case 0:
                    print("Vou êtes déconnecté.")
                    break
                case _:
                    print('choix invalide')
        else:
            print('choix doit etre un chiffre')

# Menu apprenant
def menu_apprenant(user):

    while True:
      
        print("\n----- MENU APPRENANT -----")
        print("1- Créer un ticket")
        print("2- Voir mes tickets")
        print("3- Voir mes tickets en attente")
        print("4- Voir mes tickets résolus")
        print("0- Déconnexion")
        print("-" * 40)

        choix= input('\nFaites votre choix : ')

        if choix.isnumeric():
            choix=int(choix)
            match choix:
                case 1:
                    creer_ticket(user['id_utilisateur'])

                case 2:
                    afficher_mes_tickets(user['id_utilisateur'])
                
                case 3:
                    afficher_mes_tickets_en_ettente(user['id_utilisateur'])
                
                case 4:
                    afficher_mes_tickets_resolus(user['id_utilisateur'])
               
                case 0:
                    print("Vou êtes déconnecté.")
                    break
                case _:
                    print('choix invalide')

        else:
            print('choix doit etre un chiffre')

# Main menu
def main():
    while True:
        print("\n" + "-" * 40)
        print("      HELPDESK")
        print("-" * 40)
        print("1. Se connecter")
        print("2. S'inscrire")
        print("0. Quitter")
        print("-" * 40)

        choix = input("\nFaites votre choix : ")

        if not choix.isdigit():
            print("Choix invalide")
            continue

        choix = int(choix)

        match choix:
            case 1:
                user = login()  

                role = user["role"]

                if role == "admin":
                    menu_admin(user)

                elif role == "staff":
                    menu_staff(user)

                else:
                    menu_apprenant(user)

            case 2:
                inscription()

            case 0:
                print("Au revoir")
                break

            case _:
                print("Choix invalide")
main()