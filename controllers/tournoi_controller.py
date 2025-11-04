"""
Contrôleur Tournoi - Gère la logique métier des tournois
"""

from InquirerPy import inquirer
from lib.data_base import (
    load_tournaments,
    save_tournament,
    get_tournament_rankings,
    get_tournament_by_id,
    load_players,
    update_tournament
)
from lib.validators import valider_date, formater_nom
from models.tournoi import Tournoi
from controllers.base_controller import BaseController


class TournoiController(BaseController):
    """Contrôleur pour gérer les opérations liées aux tournois"""

    def __init__(self):
        """Initialise le contrôleur des tournois"""
        super().__init__()

    def creer_tournois(self):
        """Crée un nouveau tournoi"""
        print("Création d'un nouveau tournoi")

        nom = inquirer.text(
            message="Nom du tournoi :",
            validate=lambda x: len(x) > 0 or "Le nom ne peut pas être vide"
        ).execute()

        date_debut = inquirer.text(
            message="Date de début (AAAA-MM-JJ) :",
            validate=lambda x: valider_date(x)
        ).execute()

        date_fin = inquirer.text(
            message="Date de fin (AAAA-MM-JJ) :",
            validate=lambda x: valider_date(x)
        ).execute()

        lieu = inquirer.text(
            message="Lieu du tournoi :",
            validate=lambda x: len(x) > 0 or "Le lieu ne peut pas être vide"
        ).execute()

        nombre_tours = inquirer.number(
            message="Nombre de tours :",
            min_allowed=1,
            max_allowed=20,
            default=4
        ).execute()

        description = inquirer.text(
            message="Description / Remarques (optionnel) :",
            default=""
        ).execute()

        players = load_players()
        if players:
            nombre_joueurs_par_poule = inquirer.number(
                message="Nombre de joueurs par poule (minimum 2, ou 0 pour décider plus tard) :",
                min_allowed=0,
                max_allowed=len(players),
                default=4
            ).execute()

            if nombre_joueurs_par_poule == 0:
                nombre_joueurs_par_poule = 4
                print("Note : Le nombre de joueurs par poule sera défini lors de la création des poules (défaut: 4)")
        else:
            nombre_joueurs_par_poule = 4

        tournaments = load_tournaments()
        tournaments_id = len(tournaments) + 1

        nouveau_tournois = Tournoi(
            tournoi_id=tournaments_id,
            nom=nom,
            lieu=formater_nom(lieu),
            date_debut=date_debut,
            date_fin=date_fin,
            nombre_tours=nombre_tours,
            tour_actuel=0,
            description=description,
            joueurs_ids=[]
        )

        save_tournament(nouveau_tournois)

        print(f"\nTournoi '{nom}' créé avec succès !")
        print(f"ID : {tournaments_id}")
        print(f"Dates : du {date_debut} au {date_fin}")
        print(f"Lieu : {lieu}")
        print(f"Nombre de tours : {nombre_tours}")
        if description:
            print(f"Description : {description}")

        self.attendre_utilisateur()

    def afficher_classement_tournoi(self, tournament_id):
        """
        Affiche le classement des joueurs d'un tournoi
        Args:
            tournament_id (int): L'ID du tournoi
        """
        tournoi = get_tournament_by_id(tournament_id)

        if not tournoi:
            self.afficher_message_erreur("Tournoi introuvable")
            return

        rankings = get_tournament_rankings(tournament_id)

        if not rankings:
            self.afficher_message_info(f"Aucun joueur n'a encore participé au tournoi '{tournoi['nom']}'")
            self.attendre_utilisateur()
            return

        self.afficher_titre(f"Classement du tournoi '{tournoi['nom']}'")
        print(f"Dates : du {tournoi['date_debut']} au {tournoi['date_fin']}")
        print(f"Lieu : {tournoi['lieu']}\n")
        print(f"{'Rang':<6} {'Joueur':<25} {'Points':<10} {'Diff. Manches':<15}")
        self.afficher_separateur(60)

        for i, ranking in enumerate(rankings, 1):
            player = ranking['player']
            points = ranking['points']
            diff_manches = ranking['diff_manches']

            nom_complet = f"{player['prenom']} {player['nom']}"
            diff_display = f"+{diff_manches}" if diff_manches > 0 else str(diff_manches)

            print(f"{i:<6} {nom_complet:<25} {points:<10} {diff_display:<15}")

        self.attendre_utilisateur()

    def ajouter_joueurs_tournoi(self, tournament_id):
        """
        Permet d'ajouter manuellement des joueurs à un tournoi
        Args:
            tournament_id (int): L'ID du tournoi
        """
        tournoi = get_tournament_by_id(tournament_id)

        if not tournoi:
            self.afficher_message_erreur("Tournoi introuvable")
            return

        players = load_players()

        if not players:
            self.afficher_message_info("Aucun joueur disponible. Créez d'abord des joueurs.")
            self.attendre_utilisateur()
            return

        joueurs_inscrits = tournoi.get('liste_joueurs', [])
        joueurs_disponibles = [p for p in players if p['id'] not in joueurs_inscrits]

        if not joueurs_disponibles:
            self.afficher_message_info("Tous les joueurs sont déjà inscrits à ce tournoi.")
            self.attendre_utilisateur()
            return

        print(f"\n=== Ajouter des joueurs au tournoi '{tournoi['nom']}' ===")
        print(f"Joueurs déjà inscrits : {len(joueurs_inscrits)}")
        print(f"Joueurs disponibles : {len(joueurs_disponibles)}")
        print("\nInstructions :")
        print("- Utilisez les flèches pour naviguer")
        print("- Appuyez sur ESPACE pour sélectionner/désélectionner un joueur")
        print("- Appuyez sur ENTRÉE pour valider votre sélection\n")

        choices = [
            {
                "name": (f"{p['prenom']} {p['nom']} (ID: {p['identifiant_national']}, "
                         f"Classement: {p.get('classement', 0)})"),
                "value": p['id']
            }
            for p in joueurs_disponibles
        ]

        joueurs_selectionnes = inquirer.checkbox(
            message="Sélectionnez les joueurs à ajouter :",
            choices=choices
        ).execute()

        if not joueurs_selectionnes or len(joueurs_selectionnes) == 0:
            self.afficher_message_info("Aucun joueur sélectionné. Retour au menu.")
            self.attendre_utilisateur()
            return

        if not joueurs_inscrits:
            joueurs_inscrits = []

        joueurs_inscrits.extend(joueurs_selectionnes)

        update_tournament(tournoi['id'], {'liste_joueurs': joueurs_inscrits})

        print(f"\n{len(joueurs_selectionnes)} joueur(s) ajouté(s) avec succès !")
        print(f"Total de joueurs inscrits : {len(joueurs_inscrits)}")
        self.attendre_utilisateur()
