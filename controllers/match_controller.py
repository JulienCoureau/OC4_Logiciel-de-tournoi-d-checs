"""
Contrôleur Match
"""

from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
from lib.data_base import load_matches, save_match, load_players, update_match_score
from lib.validators import ScoreValidator
from models.match import Match
from controllers.base_controller import BaseController


class MatchController(BaseController):
    """Contrôleur pour gérer les opérations liées aux matchs"""

    def __init__(self):
        """Initialise le contrôleur des matchs"""
        super().__init__()

    def creer_match(self, tournament_id):
        """Crée un nouveau match pour un tournoi"""
        print("Créer un nouveau match")

        players = load_players()

        if len(players) < 2:
            self.afficher_message_erreur(
                "Il faut au moins 2 joueurs pour créer un match, allez dans le menu joueurs pour en créer"
            )
            return

        player_choices = [
            Choice(value=p["id"], name=f"{p['prenom']} {p['nom']}")
            for p in players
        ]

        player1_id = inquirer.select(
            message="Sélectionnez le joueur 1 :",
            choices=player_choices
        ).execute()

        player2_choices = [
            Choice(value=p["id"], name=f"{p['prenom']} {p['nom']}")
            for p in players if p["id"] != player1_id
        ]

        player2_id = inquirer.select(
            message="Sélectionnez le joueur 2 :",
            choices=player2_choices
        ).execute()

        matches = load_matches()
        match_id = len(matches) + 1

        nouveau_match = Match(
            id=match_id,
            tournament_id=tournament_id,
            round_id=None,
            player1_id=player1_id,
            player2_id=player2_id,
            score_player1=None,
            score_player2=None,
            manches_player1=None,
            manches_player2=None
        )

        save_match(nouveau_match)

        player1 = next(p for p in players if p["id"] == player1_id)
        player2 = next(p for p in players if p["id"] == player2_id)

        print(f"Match créé : {player1['prenom']} {player1['nom']} vs {player2['prenom']} {player2['nom']}")
        self.attendre_utilisateur()

    def gerer_score_match(self, match_id):
        """Gère l'entrée et la modification du résultat d'un match"""
        matches = load_matches()
        match = next((m for m in matches if m["id"] == match_id), None)

        if not match:
            self.afficher_message_erreur("Match introuvable")
            return

        players = load_players()
        player1 = next((p for p in players if p["id"] == match["player1_id"]), None)
        player2 = next((p for p in players if p["id"] == match["player2_id"]), None)

        while True:
            score_display = "Pas encore de résultat"
            if match.get("score_player1") is not None and match.get("score_player2") is not None:
                if match["score_player1"] == 1:
                    score_display = f"Victoire de {player1['prenom']} {player1['nom']}"
                elif match["score_player2"] == 1:
                    score_display = f"Victoire de {player2['prenom']} {player2['nom']}"
                else:
                    score_display = "Match nul"

                if match.get("manches_player1") is not None and match.get("manches_player2") is not None:
                    score_display += f" ({match['manches_player1']}-{match['manches_player2']})"

            choix = inquirer.select(
                message=(f"Match : {player1['prenom']} {player1['nom']} vs "
                         f"{player2['prenom']} {player2['nom']} - Résultat : {score_display}"),
                choices=[
                    Choice(value="Entrer", name="1 - Entrer/Modifier le résultat"),
                    Separator(),
                    Choice(value="Retour", name="0 - Retour"),
                ],
                default="Entrer"
            ).execute()

            if choix == "Entrer":
                manches1 = inquirer.text(
                    message=f"Nombre de manches gagnées par {player1['prenom']} {player1['nom']} :",
                    validate=ScoreValidator()
                ).execute()

                manches2 = inquirer.text(
                    message=f"Nombre de manches gagnées par {player2['prenom']} {player2['nom']} :",
                    validate=ScoreValidator()
                ).execute()

                manches1_int = int(manches1)
                manches2_int = int(manches2)

                if manches1_int > manches2_int:
                    score1, score2 = 1, 0
                    message_resultat = f"Victoire de {player1['prenom']} {player1['nom']}"
                elif manches1_int < manches2_int:
                    score1, score2 = 0, 1
                    message_resultat = f"Victoire de {player2['prenom']} {player2['nom']}"
                else:
                    score1, score2 = 0.5, 0.5
                    message_resultat = "Match nul"

                update_match_score(match_id, score1, score2, manches1_int, manches2_int)

                matches = load_matches()
                match = next((m for m in matches if m["id"] == match_id), None)

                print(f"\nRésultat enregistré : {message_resultat}")
                print(f"{player1['prenom']} {player1['nom']} : {score1} point(s) - {manches1} manche(s)")
                print(f"{player2['prenom']} {player2['nom']} : {score2} point(s) - {manches2} manche(s)")
                self.attendre_utilisateur()
            elif choix == "Retour":
                break
