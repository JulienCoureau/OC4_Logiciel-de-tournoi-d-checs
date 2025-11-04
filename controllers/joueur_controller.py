"""
Contrôleur Joueur - Gère la logique métier des joueurs
"""

from InquirerPy import inquirer
from lib.data_base import load_players, save_player
from lib.validators import (
    NomValidator,
    DateValidator,
    IdentifiantNationalValidator,
    formater_nom,
    formater_identifiant_national
)
from models.joueur import Joueur
from controllers.base_controller import BaseController


class JoueurController(BaseController):
    """Contrôleur pour gérer les opérations liées aux joueurs"""

    def __init__(self):
        """Initialise le contrôleur des joueurs"""
        super().__init__()

    def creer_joueur(self):
        """Crée un nouveau joueur"""
        print("Créer un nouveau joueur")

        nom = inquirer.text(
            message="Nom du joueur :",
            validate=NomValidator()
        ).execute()

        prenom = inquirer.text(
            message="Prénom du joueur :",
            validate=NomValidator()
        ).execute()

        date_naissance = inquirer.text(
            message="Date de naissance (AAAA-MM-JJ) :",
            validate=DateValidator()
        ).execute()

        identifiant_national = inquirer.text(
            message="Identifiant national d'échecs (ex: AB12345) :",
            validate=IdentifiantNationalValidator()
        ).execute()

        players = load_players()
        player_id = len(players) + 1

        nouveau_joueur = Joueur(
            joueur_id=player_id,
            nom=formater_nom(nom),
            prenom=formater_nom(prenom),
            date_naissance=date_naissance,
            identifiant_national=formater_identifiant_national(identifiant_national),
            classement=0
        )

        save_player(nouveau_joueur)

        print(f"\nJoueur '{prenom} {nom}' créé avec succès !")
        print(f"ID : {player_id}")
        print("Identifiant national : " + formater_identifiant_national(identifiant_national))
        print("Classement initial : 0")
        self.attendre_utilisateur()

    def afficher_liste_joueurs(self):
        """Affiche la liste de tous les joueurs"""
        players = load_players()

        if not players:
            self.afficher_liste_vide("joueur")
            return

        players_sorted = sorted(players, key=lambda x: (x['nom'].lower(), x['prenom'].lower()))

        self.afficher_titre("Liste des joueurs")
        for i, player in enumerate(players_sorted, 1):
            id_nat = player.get('identifiant_national', 'N/A')
            classement = player.get('classement', 0)
            print(f"{i}. {player['prenom']} {player['nom']} - ID: {id_nat} - Classement: {classement}")

        self.attendre_utilisateur()
