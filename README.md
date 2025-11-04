# Gestionnaire de Tournois d'Échecs

## Description

Cette application en ligne de commande est un projet réalisé dans le cadre de ma formation Développeur d'Application Python sur OpenClassrooms.

Ce projet avait pour but de nous initier au Design Pattern MVC (Modèle-Vue-Contrôleur) et à la Programmation Orientée Objet (POO).

Au niveau fonctionnel, l'application permet de créer et gérer des tournois d'échecs. Les informations d'un tournoi doivent être saisies et les joueurs ajoutés, puis l'application génère les tours de jeu (avec les matchs qu'ils contiennent) et permet à l'utilisateur de saisir les résultats des matchs. Une fois le nombre de tours approprié atteint, l'application clôture le tournoi et renvoie le classement des joueurs.

## Fonctionnalités

### Gestion des joueurs
- Ajout de nouveaux joueurs avec nom, prénom, date de naissance et identifiant national d'échecs
- Modification des informations d'un joueur
- Affichage de la liste complète des joueurs

### Gestion des tournois
- Création de tournois avec nom, lieu, dates de début et fin, nombre de tours et description
- Ajout de joueurs à un tournoi
- Lancement et gestion des tours
- Saisie des résultats des matchs

### Génération automatique des appariements
- Premier tour : appariement aléatoire des joueurs
- Tours suivants : appariement basé sur les scores
- Évitement des matchs en double (un joueur ne rencontre jamais deux fois le même adversaire)

### Système de points
- Victoire : 1 point
- Défaite : 0 point
- Match nul : 0,5 point pour chaque joueur

### Rapports
- Liste de tous les joueurs (ordre alphabétique)
- Liste de tous les tournois
- Détails d'un tournoi (dates, joueurs, tours, matchs)
- Classement final avec statistiques détaillées

### Sauvegarde et chargement des données
- Les données des joueurs et des tournois sont sauvegardées dans des fichiers JSON
- Chargement automatique des données à l'exécution pour restaurer l'état précédent

### Architecture propre et maintenable
- Respect du modèle MVC (Modèle-Vue-Contrôleur)
- Conformité avec PEP 8 grâce à Flake8

## Installation

### Prérequis
- Python 3.8 ou supérieur
- pip

### Étapes d'installation

1. **Téléchargez le projet depuis Github**

Soit directement (format zip), soit en clonant le projet en utilisant la commande suivante dans Git Bash :

\`\`\`bash
git clone <URL du repo>
\`\`\`

2. **Créez un environnement virtuel Python**

Exécutez la commande suivante dans le Terminal :

\`\`\`bash
python -m venv venv
\`\`\`

(venv étant le nom de l'environnement, vous pouvez le changer)

3. **Activez votre environnement**

Sur macOS/Linux :
\`\`\`bash
source venv/bin/activate
\`\`\`

Sur Windows :
\`\`\`bash
venv\Scripts\activate
\`\`\`

4. **Téléchargez les packages Python nécessaires**

\`\`\`bash
pip install -r requirements.txt
\`\`\`

## Utilisation

### Lancer l'application

Vous pouvez maintenant exécuter l'application, soit à l'aide de l'IDE de votre choix, soit directement depuis le Terminal, à l'aide de la commande suivante :

\`\`\`bash
python main.py
\`\`\`

### Navigation

L'application se compose d'une suite de menus successifs. Chaque menu indique les actions possibles. Les différentes actions s'exécutent en sélectionnant l'option souhaitée avec les flèches du clavier puis en appuyant sur la touche Entrée.

### Workflow recommandé

1. Menu Gestion des joueurs → Ajouter un nouveau joueur (créer au moins 2 joueurs)
2. Menu Gestion des tournois → Créer un nouveau tournoi
3. Sélectionner les joueurs participants
4. Lancer le tournoi et saisir les résultats au fur et à mesure
5. Consulter les rapports pour voir le classement final

## Structure du projet

\`\`\`
Projet_4/
├── main.py                      # Point d'entrée de l'application
├── requirements.txt             # Dépendances Python
├── README.md                    # Documentation du projet
├── .flake8                      # Configuration flake8
├── .gitignore                   # Fichiers à ignorer par Git
│
├── models/                      # Modèles de données
│   ├── joueur.py               # Classe Joueur
│   ├── tournoi.py              # Classe Tournoi
│   ├── tour.py                 # Classe Tour (ronde)
│   └── match.py                # Classe Match
│
├── controllers/                 # Contrôleurs (logique métier)
│   ├── base_controller.py      # Contrôleur de base
│   ├── joueur_controller.py    # Gestion des joueurs
│   ├── tournoi_controller.py   # Gestion des tournois
│   ├── tour_controller.py      # Gestion des rondes
│   ├── match_controller.py     # Gestion des matchs
│   └── rapport_controller.py   # Génération des rapports
│
├── lib/                         # Bibliothèques utilitaires
│   ├── data_base.py            # Gestion des données JSON
│   └── validators.py           # Validation des entrées
│
├── data/                        # Données persistantes (JSON)
│   ├── joueurs.json
│   └── tournois.json
│
├── exports/                     # Exports de rapports
│
├── scripts/                     # Scripts utilitaires
│
└── flake8_rapport/             # Rapport de conformité PEP 8
    └── index.html
\`\`\`

## Génération d'un rapport Flake8-HTML

Pour générer un nouveau rapport flake8-html vous confirmant que le code est conforme à la PEP 8, utilisez la commande suivante :

\`\`\`bash
python -m flake8 controllers/ lib/ models/ main.py --format=html --htmldir=flake8_rapport --max-line-length=119
\`\`\`

Le rapport se trouvera dans le dossier `flake8_rapport/` et pourra être consulté en ouvrant le fichier `index.html` dans un navigateur.

## Architecture

### Modèle MVC (Model-View-Controller)

- **Models** : Classes représentant les entités métier (Joueur, Tournoi, Tour, Match)
- **Controllers** : Logique applicative et gestion des interactions
- **View** : Interface utilisateur en ligne de commande (InquirerPy)

### Persistance des données

Les données sont stockées au format JSON dans le dossier `data/` :
- `joueurs.json` : Liste de tous les joueurs enregistrés
- `tournois.json` : Liste de tous les tournois avec leurs tours et matchs

## Auteur

Julien Coureau - Formation OpenClassrooms Développeur d'Application Python

##  Support

En cas de problème :
1. Vérifiez que toutes les dépendances sont installées
2. Assurez-vous que l'environnement virtuel est activé
3. Vérifiez que les dossiers `data/` et `exports/` existent
4. Consultez les logs d'erreur pour plus de détails

## Mises à jour futures possibles

- [ ] Interface graphique (GUI)
- [ ] Export des rapports en PDF
- [ ] Statistiques avancées des joueurs
- [ ] Gestion de plusieurs tournois simultanés
- [ ] Système de classement ELO
- [ ] Historique des parties
- [ ] Notifications par email
