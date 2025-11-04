"""
Contrôleur pour la gestion des rapports
"""
import os
from datetime import datetime
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from lib.data_base import (
    load_players,
    load_tournaments,
    get_rounds_by_tournament,
    load_matches,
    get_all_players_global_rankings,
    get_tournament_player_stats,
    get_tournament_by_id
)
from controllers.base_controller import BaseController

EXPORT_DIR = "exports"


class RapportController(BaseController):
    """Contrôleur pour gérer les opérations liées aux rapports"""

    def __init__(self):
        """Initialise le contrôleur des rapports"""
        super().__init__()

    def _ensure_export_dir(self):
        """Crée le dossier exports s'il n'existe pas"""
        if not os.path.exists(EXPORT_DIR):
            os.makedirs(EXPORT_DIR)

    def _export_to_file(self, content, filename):
        """Exporte le contenu dans un fichier texte"""
        self._ensure_export_dir()
        filepath = os.path.join(EXPORT_DIR, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"\n✅ Rapport exporté : {filepath}")

    def rapport_joueurs_global(self):
        """Affiche le classement global de tous les joueurs"""
        rankings = get_all_players_global_rankings()

        if not rankings:
            self.afficher_message_erreur("Aucun joueur enregistré.")
            return

        content = []
        content.append("="*90)
        content.append("CLASSEMENT GLOBAL DES JOUEURS (par ordre alphabétique)")
        content.append("="*90)
        content.append(f"{'Rank':<6} {'Nom':<25} {'Points':<10} {'Tournois':<12} {'Matchs':<10} {'Diff':<8}")
        content.append("-"*90)

        rankings_alpha = sorted(rankings, key=lambda x: (x["player"]["nom"].lower(), x["player"]["prenom"].lower()))

        rank_map = {r["player"]["id"]: i+1 for i, r in enumerate(rankings)}

        for player_data in rankings_alpha:
            player = player_data["player"]
            rank = rank_map[player["id"]]
            nom_complet = f"{player['nom']} {player['prenom']}"
            points = player_data["total_points"]
            tournois = player_data["total_tournaments"]
            matchs = player_data["total_matches"]
            diff = player_data["total_diff"]

            content.append(f"{rank:<6} {nom_complet:<25} {points:<10.1f} {tournois:<12} {matchs:<10} {diff:>+8}")

        content.append("="*90)

        print("\n" + "\n".join(content))

        export = self.confirmer_action("Voulez-vous exporter ce rapport ?", defaut=False)

        if export:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"rapport_joueurs_global_{timestamp}.txt"
            self._export_to_file("\n".join(content), filename)

        self.attendre_utilisateur()

    def rapport_tournois_liste(self):
        """Affiche la liste des tournois et permet de sélectionner un pour voir les détails"""
        tournaments = load_tournaments()

        if not tournaments:
            self.afficher_message_erreur("Aucun tournoi enregistré.")
            return

        while True:
            choices = [
                Choice(value=t['id'], name=f"{t['nom']} ({t.get('date_debut', 'N/A')} - {t['lieu']})")
                for t in tournaments
            ]
            choices.append(Choice(value=None, name="Retour"))

            tournament_id = inquirer.select(
                message="Sélectionnez un tournoi pour voir les détails",
                choices=choices
            ).execute()

            if tournament_id is None:
                return

            self.rapport_tournoi_details(tournament_id)

    def rapport_tournoi_details(self, tournament_id):
        """Affiche les détails d'un tournoi avec options"""
        tournament = None
        tournaments = load_tournaments()
        for t in tournaments:
            if t['id'] == tournament_id:
                tournament = t
                break

        if not tournament:
            self.afficher_message_erreur("Tournoi introuvable.")
            return

        while True:
            choix = inquirer.select(
                message=f"Tournoi '{tournament['nom']}' - Rapports",
                choices=[
                    Choice(value="matchs", name="1 - Liste des matchs"),
                    Choice(value="joueurs", name="2 - Classement des joueurs (alphabétique)"),
                    Choice(value=None, name="Retour")
                ]
            ).execute()

            if choix is None:
                return
            elif choix == "matchs":
                self.rapport_tournoi_matchs(tournament_id)
            elif choix == "joueurs":
                self.rapport_tournoi_joueurs_classement(tournament_id)

    def rapport_tournoi_matchs(self, tournament_id):
        """Affiche tous les matchs d'un tournoi regroupés par tours"""
        tournament = get_tournament_by_id(tournament_id)
        if not tournament:
            self.afficher_message_erreur("Tournoi introuvable.")
            return

        rounds = get_rounds_by_tournament(tournament_id)

        if not rounds:
            self.afficher_message_erreur(f"Aucun tour créé pour le tournoi '{tournament['nom']}'.")
            return

        all_matches = load_matches()
        all_players = load_players()

        date_debut = str(tournament.get('date_debut', 'N/A')).split(' ')[0]
        date_fin = str(tournament.get('date_fin', 'N/A')).split(' ')[0]

        content = []
        content.append("="*70)
        content.append(f"MATCHS DU TOURNOI '{tournament['nom']}'")
        content.append("="*70)

        for round_data in rounds:
            content.append(f"\n{'='*70}")
            content.append(f"  {round_data['nom']} ({date_debut} - {date_fin})")
            content.append(f"{'='*70}")

            match_ids = round_data.get('match_ids', [])
            round_matches = [m for m in all_matches if m['id'] in match_ids]

            if not round_matches:
                content.append("  Aucun match dans ce tour")
            else:
                for i, match in enumerate(round_matches, 1):
                    player1 = next((p for p in all_players if p['id'] == match['player1_id']), None)
                    player2 = next((p for p in all_players if p['id'] == match['player2_id']), None)

                    if player1 and player2:
                        if match.get('player1_blanc'):
                            p1_color = "⚪"
                            p2_color = "⚫"
                        else:
                            p1_color = "⚫"
                            p2_color = "⚪"

                        manches1 = match.get('manches_player1')
                        manches2 = match.get('manches_player2')

                        if manches1 is not None and manches2 is not None:
                            score_display = f"{manches1} - {manches2}"
                        else:
                            score_display = "Pas encore de résultat"

                        match_line = f"  Match {i}: {p1_color} {player1['prenom']} {player1['nom']} vs "
                        match_line += f"{p2_color} {player2['prenom']} {player2['nom']} - Score: {score_display}"
                        content.append(match_line)

        content.append("\n" + "="*70)

        print("\n" + "\n".join(content))

        export = self.confirmer_action("Voulez-vous exporter ce rapport ?", defaut=False)

        if export:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"rapport_matchs_{tournament['nom'].replace(' ', '_')}_{timestamp}.txt"
            self._export_to_file("\n".join(content), filename)

        self.attendre_utilisateur()

    def rapport_tournoi_joueurs_classement(self, tournament_id):
        """Affiche le classement des joueurs d'un tournoi par ordre alphabétique"""
        tournament = None
        tournaments = load_tournaments()
        for t in tournaments:
            if t['id'] == tournament_id:
                tournament = t
                break

        if not tournament:
            self.afficher_message_erreur("Tournoi introuvable.")
            return

        stats = get_tournament_player_stats(tournament_id)

        if not stats:
            self.afficher_message_erreur(f"Aucun joueur dans le tournoi '{tournament['nom']}'.")
            return

        stats_by_points = sorted(stats, key=lambda x: (x["points"], x["diff"]), reverse=True)
        rank_map = {}
        for i, s in enumerate(stats_by_points):
            rank_map[s["player"]["id"]] = i + 1

        content = []
        content.append("="*85)
        content.append(f"CLASSEMENT DU TOURNOI '{tournament['nom']}' (par ordre alphabétique)")
        content.append("="*85)
        content.append(f"{'Rank':<6} {'Nom':<30} {'Points':<10} {'Matchs':<10} {'Diff':<8}")
        content.append("-"*85)

        for player_data in stats:
            player = player_data["player"]
            rank = rank_map[player["id"]]
            nom_complet = f"{player['nom']} {player['prenom']}"
            points = player_data["points"]
            matchs = player_data["matches_played"]
            diff = player_data["diff"]

            content.append(f"{rank:<6} {nom_complet:<30} {points:<10.1f} {matchs:<10} {diff:>+8}")

        content.append("="*85)

        print("\n" + "\n".join(content))

        export = self.confirmer_action("Voulez-vous exporter ce rapport ?", defaut=False)

        if export:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"rapport_classement_{tournament['nom'].replace(' ', '_')}_{timestamp}.txt"
            self._export_to_file("\n".join(content), filename)

        self.attendre_utilisateur()
