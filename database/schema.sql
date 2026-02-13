CREATE DATABASE helpdesk;

USE helpdesk;

CREATE TABLE utilisateurs (
    id_utilisateur INT AUTO_INCREMENT PRIMARY KEY,
    prenom VARCHAR(50) NOT NULL,
    nom VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin', 'apprenant', 'staff') NOT NULL DEFAULT 'apprenant',
    date_inscription DATETIME DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE demandes (
    id_demande INT AUTO_INCREMENT PRIMARY KEY,
    id_utilisateur INT NOT NULL,
    titre VARCHAR(100) NOT NULL,
    description TEXT,
    niveau_urgence ENUM('faible', 'moyenne', 'elevee') NOT NULL DEFAULT 'faible',
    etat ENUM("En attente", "En cours", "Résolu") NOT NULL DEFAULT 'En attente',
    date_demande DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_id_utilisateur FOREIGN KEY (id_utilisateur) REFERENCES utilisateurs(id_utilisateur) ON DELETE CASCADE
);

INSERT INTO utilisateurs(prenom, nom, email, password) VALUES("Super", "Admin", "admin@gmail.com", "pass");

SELECT 
    u.prenom,
    u.nom,
    d.titre,
    d.description,
    d.niveau_urgence,
    d.etat,
    d.date_demande
FROM demandes d
JOIN utilisateurs u ON d.id_utilisateur = u.id_utilisateur;

