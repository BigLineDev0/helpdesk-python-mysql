# Système de suivi d'incidents (Helpdesk) Python & MySQL

## Description
Ce projet est un Système de suivi d'incidents (Helpdesk) avec authentification sécurisée développée en Python avec une base de données MySQL.

Il permet aux utilisateurs de déclarer des incidents, de suivre leur état et de garantir que seul l'auteur d'un ticket (ou un administrateur) peut interagir avec ses propres demandes via un système d'authentification robuste.

Ce projet a été réalisé dans le cadre d’un apprentissage du développement backend avec Python et MySQL.

---

## Fonctionnalités
- Inscription (Sign-up)
- Connexion (Login)
- Création et liste des Tickets
- Suivi du Statut d'un Ticket
- Accès globale de l'admin
- Lister, modifier et supprimer des utilisateurs uniquement par admin
- Déconnexion (Logout)

---

## Technologies utilisées
- Python 3
- MySQL
- MySQL Connector
- Git & GitHub
- Environnement virtuel Python (env)

---

## Installation

1. Cloner le projet :
```bash
git clone https://github.com/BigLineDev0/helpdesk-python-mysql.git

```

## Création environement virtuel et activation

- python3 -m venv .env

- source venv .env/bin/activate

## Installer les dépendances
- pip install mysql-connector-python
- pip install bcrypt

## Configurer la base de données

- Créer la base MySQL

- Importer le script SQL (tables + contraintes) dans database/schema_support.sql

- Modifier le fichier database/db_connexion-exemple.py par db_connexion.py

- Mettre à jour les paramètres de connexion dans database/db_connexion.py

## Lancement
- python main.py