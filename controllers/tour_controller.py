"""
Contrôleur Tour - Gère la logique métier des tours et des poules
"""

import random
from datetime import datetime
from InquirerPy import inquirer
from lib.data_base import (
    load_players,
    get_tournament_by_id,
    update_tournament,
    save_round,
    load_rounds,
    get_rounds_by_tournament,
    save_match,
    load_matches,
    get_tournament_rankings,
    get_matches_by_tournament
)
from models.tour import Tour
from models.match import Match
from controllers.base_controller import BaseController


class TourController(BaseController):
    """Contrôleur pour gérer les opérations liées aux tours et poules"""

    def __init__(self):
        """Initialise le contrôleur des tours"""
        super().__init__()

    def creer_poules(self, tournament_id):
        """
        Crée des poules aléatoires pour un tournoi
        Args:
            tournament_id (int): L'ID du tournoi
        """
        tournoi = get_tournament_by_id(tournament_id)

        if not tournoi:
            self.afficher_message_erreur("Tournoi introuvable")
            return

        joueurs_inscrits = tournoi.get('liste_joueurs', [])

        if len(joueurs_inscrits) < 2:
            self.afficher_message_erreur(
                "Il faut au moins 2 joueurs inscrits pour créer des poules. "
                "Ajoutez d'abord des joueurs au tournoi via 'Ajouter des joueurs'"
            )
            return

        all_players = load_players()
        players = [p for p in all_players if p['id'] in joueurs_inscrits]

        print(f"\nCréation des poules pour le tournoi '{tournoi['nom']}'")
        print(f"Nombre de joueurs inscrits : {len(players)}")

        joueurs_par_poule = int(tournoi.get("nombre_joueurs_par_poule", 4))
        if joueurs_par_poule < 2:
            joueurs_par_poule = 4

        modifier = inquirer.confirm(
            message=f"Utiliser {joueurs_par_poule} joueurs par poule ?",
            default=True
        ).execute()

        if not modifier:
            joueurs_par_poule = inquirer.text(
                message="Nombre de joueurs par poule :",
                validate=lambda x: x.isdigit() and int(x) >= 2 or "Minimum 2 joueurs par poule"
            ).execute()
            joueurs_par_poule = int(joueurs_par_poule)

        if joueurs_par_poule < 2:
            print("\nErreur : Le nombre de joueurs par poule doit être au moins 2")
            input("Appuyez sur Entrée pour continuer")
            return

        players_shuffled = players.copy()
        random.shuffle(players_shuffled)

        poules = []
        for i in range(0, len(players_shuffled), joueurs_par_poule):
            poule = [p["id"] for p in players_shuffled[i:i + joueurs_par_poule]]
            if poule:
                poules.append(poule)

        update_tournament(tournament_id, {
            "poules": poules,
            "nombre_joueurs_par_poule": joueurs_par_poule
        })

        print(f"\n{len(poules)} poule(s) créée(s) :")
        for i, poule in enumerate(poules, 1):
            print(f"\nPoule {i} :")
            for player_id in poule:
                player = next((p for p in players if p["id"] == player_id), None)
                if player:
                    print(f"  - {player['prenom']} {player['nom']}")

        self.attendre_utilisateur()

    def generer_nouveau_tour(self, tournament_id):
        """
        Génère un nouveau tour avec les paires automatiques
        Args:
            tournament_id (int): L'ID du tournoi
        """
        tournoi = get_tournament_by_id(tournament_id)

        if not tournoi:
            self.afficher_message_erreur("Tournoi introuvable")
            return

        joueurs_inscrits = tournoi.get('liste_joueurs', [])
        if not joueurs_inscrits or len(joueurs_inscrits) < 2:
            self.afficher_message_erreur(
                "Il faut au moins 2 joueurs inscrits pour générer un tour. "
                "Ajoutez d'abord des joueurs au tournoi via 'Ajouter des joueurs'"
            )
            return

        if not tournoi.get("poules"):
            self.afficher_message_erreur("Aucune poule n'a été créée pour ce tournoi. "
                                         "Veuillez d'abord créer des poules")
            return

        rounds = get_rounds_by_tournament(tournament_id)
        nombre_tours_max = int(tournoi.get("nombre_tours", 4))

        if len(rounds) >= nombre_tours_max:
            print(f"\nLe nombre maximum de tours ({nombre_tours_max}) a été atteint pour ce tournoi")
            input("Appuyez sur Entrée pour continuer")
            return

        round_number = len(rounds) + 1

        all_rounds = load_rounds()
        round_id = len(all_rounds) + 1

        nouveau_tour = Tour(
            tour_id=round_id,
            tournament_id=tournament_id,
            round_number=round_number,
            nom=f"Round {round_number}",
            date_debut=datetime.now().strftime("%Y-%m-%d %H:%M"),
            date_fin=None,
            match_ids=[]
        )

        if round_number == 1:
            match_ids = self._generer_paires_premier_tour(tournament_id, round_id, tournoi["poules"])
        else:
            match_ids = self._generer_paires_tours_suivants(tournament_id, round_id)

        nouveau_tour.match_ids = match_ids
        save_round(nouveau_tour)

        liste_tours = tournoi.get("liste_tours", [])
        liste_tours.append(round_id)

        update_tournament(tournament_id, {
            "tour_actuel": round_number,
            "liste_tours": liste_tours
        })

        print(f"\n{nouveau_tour.nom} créé avec {len(match_ids)} match(s)")
        print(f"Tour actuel : {round_number}/{nombre_tours_max}")
        self.attendre_utilisateur()

    def _generer_paires_premier_tour(self, tournament_id, round_id, poules):
        """
        Génère les paires du premier tour (aléatoires dans chaque poule)
        Args:
            tournament_id (int): L'ID du tournoi
            round_id (int): L'ID du tour
            poules (list): Liste des poules (chaque poule est une liste d'IDs de joueurs)
        Returns:
            list: Liste des IDs des matchs créés
        """
        all_matches = load_matches()
        match_ids = []

        for poule in poules:
            poule_shuffled = poule.copy()
            random.shuffle(poule_shuffled)

            for i in range(0, len(poule_shuffled) - 1, 2):
                if i + 1 < len(poule_shuffled):
                    match_id = len(all_matches) + len(match_ids) + 1

                    nouveau_match = Match(
                        match_id=match_id,
                        tournament_id=tournament_id,
                        round_id=round_id,
                        player1_id=poule_shuffled[i],
                        player2_id=poule_shuffled[i + 1],
                        score_player1=None,
                        score_player2=None,
                        manches_player1=None,
                        manches_player2=None
                    )

                    save_match(nouveau_match)
                    match_ids.append(match_id)

        return match_ids

    def _generer_paires_tours_suivants(self, tournament_id, round_id):
        """
        Génère les paires des tours suivants (selon le classement)
        Args:
            tournament_id (int): L'ID du tournoi
            round_id (int): L'ID du tour
        Returns:
            list: Liste des IDs des matchs créés
        """
        rankings = get_tournament_rankings(tournament_id)

        if len(rankings) < 2:
            print("Pas assez de joueurs pour générer un tour")
            return []

        existing_matches = get_matches_by_tournament(tournament_id)
        played_pairs = set()
        for match in existing_matches:
            pair = tuple(sorted([match["player1_id"], match["player2_id"]]))
            played_pairs.add(pair)

        available_players = [r["player"]["id"] for r in rankings]
        pairs = []

        while len(available_players) >= 2:
            player1_id = available_players[0]
            paired = False

            for i in range(1, len(available_players)):
                player2_id = available_players[i]
                pair = tuple(sorted([player1_id, player2_id]))

                if pair not in played_pairs:
                    pairs.append((player1_id, player2_id))
                    played_pairs.add(pair)
                    available_players.remove(player1_id)
                    available_players.remove(player2_id)
                    paired = True
                    break

            if not paired:
                print(f"Attention : Impossible de trouver un adversaire pour le joueur {player1_id}")
                available_players.remove(player1_id)

        all_matches = load_matches()
        match_ids = []

        for player1_id, player2_id in pairs:
            match_id = len(all_matches) + len(match_ids) + 1

            nouveau_match = Match(
                match_id=match_id,
                tournament_id=tournament_id,
                round_id=round_id,
                player1_id=player1_id,
                player2_id=player2_id,
                score_player1=None,
                score_player2=None,
                manches_player1=None,
                manches_player2=None
            )

            save_match(nouveau_match)
            match_ids.append(match_id)

        return match_ids

    def afficher_tours(self, tournament_id):
        """
        Affiche tous les tours d'un tournoi
        Args:
            tournament_id (int): L'ID du tournoi
        """
        tournoi = get_tournament_by_id(tournament_id)

        if not tournoi:
            self.afficher_message_erreur("Tournoi introuvable")
            return

        rounds = get_rounds_by_tournament(tournament_id)

        if not rounds:
            self.afficher_message_info(f"Aucun tour n'a encore été créé pour le tournoi '{tournoi['nom']}'")
            self.attendre_utilisateur()
            return

        self.afficher_titre(f"Tours du tournoi '{tournoi['nom']}'")

        for round_data in rounds:
            print(round_data['nom'])
            print(f"  Début : {round_data['date_debut']}")
            if round_data['date_fin']:
                print(f"  Fin : {round_data['date_fin']}")
            else:
                print("  Fin : En cours")
            print(f"  Nombre de matchs : {len(round_data['match_ids'])}")
            print()

        self.attendre_utilisateur()
