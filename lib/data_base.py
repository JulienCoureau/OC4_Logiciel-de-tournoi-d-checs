"""
Module de gestion de la base de données JSON
Gère la persistance des données avec support des classes modèles
"""
import json
from pathlib import Path
from models.joueur import Joueur
from models.tournoi import Tournoi
from models.match import Match
from models.tour import Tour

DATA_DIR = Path("data")
TOURNAMENTS_FILE = DATA_DIR / "tournaments.json"
PLAYERS_FILE = DATA_DIR / "players.json"
MATCHES_FILE = DATA_DIR / "matches.json"
ROUNDS_FILE = DATA_DIR / "rounds.json"


def init_database():
    """Initialise le dossier de données et les fichiers JSON s'ils n'existent pas"""
    DATA_DIR.mkdir(exist_ok=True)

    for file in [TOURNAMENTS_FILE, PLAYERS_FILE, MATCHES_FILE, ROUNDS_FILE]:
        if not file.exists():
            with open(file, 'w', encoding='utf-8') as f:
                json.dump([], f)


# ______________________________________________________________#
# _____Gestion des tournois______#

def save_tournament(tournament):
    """
    Sauvegarde un nouveau tournoi
    Args:
        tournament (Tournoi ou dict): Instance de Tournoi ou dictionnaire
    """
    init_database()
    tournaments = load_tournaments()

    if isinstance(tournament, Tournoi):
        tournament = tournament.to_dict()

    tournaments.append(tournament)

    with open(TOURNAMENTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tournaments, f, indent=2, ensure_ascii=False)


def load_tournaments():
    """
    Charge tous les tournois depuis le fichier JSON
    Returns:
        list: Liste de dictionnaires de tournois
    """
    init_database()

    try:
        with open(TOURNAMENTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        with open(TOURNAMENTS_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []


def load_tournaments_as_objects():
    """
    Charge tous les tournois comme instances de la classe Tournoi
    Returns:
        list: Liste d'instances de Tournoi
    """
    tournaments_data = load_tournaments()
    return [Tournoi.from_dict(t) for t in tournaments_data]


def get_tournament_by_id(tournament_id):
    """
    Récupère un tournoi spécifique par son ID
    Args:
        tournament_id (int): L'ID du tournoi à récupérer
    Returns:
        dict: Le tournoi trouvé, ou None si non trouvé
    """
    tournaments = load_tournaments()

    for tournament in tournaments:
        if tournament["id"] == tournament_id:
            return tournament

    return None


def get_tournament_by_id_as_object(tournament_id):
    """
    Récupère un tournoi spécifique comme instance de Tournoi
    Args:
        tournament_id (int): L'ID du tournoi
    Returns:
        Tournoi: Instance de Tournoi ou None
    """
    tournament_data = get_tournament_by_id(tournament_id)
    return Tournoi.from_dict(tournament_data) if tournament_data else None


def update_tournament(tournament_id, updated_data):
    """
    Met à jour un tournoi existant
    Args:
        tournament_id (int): L'ID du tournoi à modifier
        updated_data (dict): Les nouvelles données
    Returns:
        bool: True si la mise à jour a réussi, False sinon
    """
    tournaments = load_tournaments()

    for i, tournament in enumerate(tournaments):
        if tournament["id"] == tournament_id:
            tournaments[i].update(updated_data)

            with open(TOURNAMENTS_FILE, 'w', encoding='utf-8') as f:
                json.dump(tournaments, f, indent=2, ensure_ascii=False)

            return True

    return False


# ______________________________________________________________#
# _____Gestion des joueurs______#

def save_player(player):
    """
    Sauvegarde un nouveau joueur
    Args:
        player (Joueur ou dict): Instance de Joueur ou dictionnaire
    """
    init_database()
    players = load_players()

    if isinstance(player, Joueur):
        player = player.to_dict()

    players.append(player)

    with open(PLAYERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(players, f, indent=2, ensure_ascii=False)


def load_players():
    """
    Charge tous les joueurs depuis le fichier JSON
    Returns:
        list: Liste de dictionnaires de joueurs
    """
    init_database()

    try:
        with open(PLAYERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        with open(PLAYERS_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []


def load_players_as_objects():
    """
    Charge tous les joueurs comme instances de la classe Joueur
    Returns:
        list: Liste d'instances de Joueur
    """
    players_data = load_players()
    return [Joueur.from_dict(p) for p in players_data]


def get_player_by_id(player_id):
    """
    Récupère un joueur spécifique par son ID
    Args:
        player_id (int): L'ID du joueur à récupérer
    Returns:
        dict: Le joueur trouvé, ou None si non trouvé
    """
    players = load_players()

    for player in players:
        if player["id"] == player_id:
            return player

    return None


def get_player_by_id_as_object(player_id):
    """
    Récupère un joueur spécifique comme instance de Joueur
    Args:
        player_id (int): L'ID du joueur
    Returns:
        Joueur: Instance de Joueur ou None
    """
    player_data = get_player_by_id(player_id)
    return Joueur.from_dict(player_data) if player_data else None


def update_player(player_id, updated_data):
    """
    Met à jour un joueur existant
    Args:
        player_id (int): L'ID du joueur à modifier
        updated_data (dict): Les nouvelles données
    Returns:
        bool: True si la mise à jour a réussi, False sinon
    """
    players = load_players()

    for i, player in enumerate(players):
        if player["id"] == player_id:
            players[i].update(updated_data)

            with open(PLAYERS_FILE, 'w', encoding='utf-8') as f:
                json.dump(players, f, indent=2, ensure_ascii=False)

            return True

    return False


# ______________________________________________________________#
# _____Gestion des matchs______#

def save_match(match):
    """
    Sauvegarde un nouveau match
    Args:
        match (Match ou dict): Instance de Match ou dictionnaire
    """
    init_database()
    matches = load_matches()

    if isinstance(match, Match):
        match = match.to_dict()

    matches.append(match)

    with open(MATCHES_FILE, 'w', encoding='utf-8') as f:
        json.dump(matches, f, indent=2, ensure_ascii=False)


def load_matches():
    """
    Charge tous les matchs depuis le fichier JSON
    Returns:
        list: Liste de dictionnaires de matchs
    """
    init_database()

    try:
        with open(MATCHES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        with open(MATCHES_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []


def load_matches_as_objects():
    """
    Charge tous les matchs comme instances de la classe Match
    Returns:
        list: Liste d'instances de Match
    """
    matches_data = load_matches()
    return [Match.from_dict(m) for m in matches_data]


def get_matches_by_tournament(tournament_id):
    """
    Récupère tous les matchs d'un tournoi spécifique
    Args:
        tournament_id (int): L'ID du tournoi
    Returns:
        list: Liste des matchs du tournoi
    """
    matches = load_matches()
    return [match for match in matches if match["tournament_id"] == tournament_id]


def update_match_score(match_id, score1, score2, manches1=None, manches2=None):
    """
    Met à jour le score d'un match
    Args:
        match_id (int): L'ID du match à modifier
        score1 (float): Points du joueur 1 (1, 0, ou 0.5)
        score2 (float): Points du joueur 2 (1, 0, ou 0.5)
        manches1 (int, optional): Nombre de manches gagnées par le joueur 1
        manches2 (int, optional): Nombre de manches gagnées par le joueur 2
    Returns:
        bool: True si la mise à jour a réussi, False sinon
    """
    matches = load_matches()

    for i, match in enumerate(matches):
        if match["id"] == match_id:
            match["score_player1"] = score1
            match["score_player2"] = score2

            if manches1 is not None:
                match["manches_player1"] = manches1
            if manches2 is not None:
                match["manches_player2"] = manches2

            with open(MATCHES_FILE, 'w', encoding='utf-8') as f:
                json.dump(matches, f, indent=2, ensure_ascii=False)

            return True

    return False


def update_match(match_id, updated_data):
    """
    Met à jour un match existant
    Args:
        match_id (int): L'ID du match à modifier
        updated_data (dict): Les nouvelles données
    Returns:
        bool: True si la mise à jour a réussi, False sinon
    """
    matches = load_matches()

    for i, match in enumerate(matches):
        if match["id"] == match_id:
            matches[i].update(updated_data)

            with open(MATCHES_FILE, 'w', encoding='utf-8') as f:
                json.dump(matches, f, indent=2, ensure_ascii=False)

            return True

    return False


# ______________________________________________________________#
# _____Gestion des tours______#

def save_round(round_data):
    """
    Sauvegarde un nouveau tour
    Args:
        round_data (Tour ou dict): Instance de Tour ou dictionnaire
    """
    init_database()
    rounds = load_rounds()

    if isinstance(round_data, Tour):
        round_data = round_data.to_dict()

    rounds.append(round_data)

    with open(ROUNDS_FILE, 'w', encoding='utf-8') as f:
        json.dump(rounds, f, indent=2, ensure_ascii=False)


def load_rounds():
    """
    Charge tous les tours depuis le fichier JSON
    Returns:
        list: Liste de dictionnaires de tours
    """
    init_database()

    try:
        with open(ROUNDS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        with open(ROUNDS_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []


def load_rounds_as_objects():
    """
    Charge tous les tours comme instances de la classe Tour
    Returns:
        list: Liste d'instances de Tour
    """
    rounds_data = load_rounds()
    return [Tour.from_dict(r) for r in rounds_data]


def get_rounds_by_tournament(tournament_id):
    """
    Récupère tous les tours d'un tournoi spécifique
    Args:
        tournament_id (int): L'ID du tournoi
    Returns:
        list: Liste des tours du tournoi, triés par numéro
    """
    rounds = load_rounds()
    tournament_rounds = [r for r in rounds if r["tournament_id"] == tournament_id]
    tournament_rounds.sort(key=lambda x: x.get("round_number", x["id"]))
    return tournament_rounds


def get_round_by_id(round_id):
    """
    Récupère un tour spécifique par son ID
    Args:
        round_id (int): L'ID du tour
    Returns:
        dict or None: Le tour trouvé ou None
    """
    rounds = load_rounds()
    for round_data in rounds:
        if round_data["id"] == round_id:
            return round_data
    return None


def get_round_by_id_as_object(round_id):
    """
    Récupère un tour spécifique comme instance de Tour
    Args:
        round_id (int): L'ID du tour
    Returns:
        Tour: Instance de Tour ou None
    """
    round_data = get_round_by_id(round_id)
    return Tour.from_dict(round_data) if round_data else None


def update_round(round_id, updated_data):
    """
    Met à jour un tour existant
    Args:
        round_id (int): L'ID du tour à modifier
        updated_data (dict): Les nouvelles données
    Returns:
        bool: True si la mise à jour a réussi, False sinon
    """
    rounds = load_rounds()

    for i, round_data in enumerate(rounds):
        if round_data["id"] == round_id:
            rounds[i].update(updated_data)

            with open(ROUNDS_FILE, 'w', encoding='utf-8') as f:
                json.dump(rounds, f, indent=2, ensure_ascii=False)

            return True

    return False


def get_matches_by_round(round_id):
    """
    Récupère tous les matchs d'un tour spécifique
    Args:
        round_id (int): L'ID du tour
    Returns:
        list: Liste des matchs du tour
    """
    matches = load_matches()
    return [m for m in matches if m.get("round_id") == round_id]


# ______________________________________________________________#
# _____Statistiques et classements______#

def get_player_tournament_points(player_id, tournament_id):
    """
    Calcule le total de points d'un joueur dans un tournoi spécifique
    Args:
        player_id (int): L'ID du joueur
        tournament_id (int): L'ID du tournoi
    Returns:
        float: Total des points du joueur dans ce tournoi
    """
    matches = get_matches_by_tournament(tournament_id)
    total_points = 0.0

    for match in matches:
        if match.get("score_player1") is not None and match.get("score_player2") is not None:
            if match["player1_id"] == player_id:
                total_points += float(match["score_player1"])
            elif match["player2_id"] == player_id:
                total_points += float(match["score_player2"])

    return total_points


def get_player_match_difference(player_id, tournament_id):
    """
    Calcule la différence de manches d'un joueur dans un tournoi
    Args:
        player_id (int): L'ID du joueur
        tournament_id (int): L'ID du tournoi
    Returns:
        int: Différence de manches (peut être négatif)
    """
    matches = get_matches_by_tournament(tournament_id)
    manches_gagnees = 0
    manches_perdues = 0

    for match in matches:
        if match.get("manches_player1") is not None and match.get("manches_player2") is not None:
            if match["player1_id"] == player_id:
                manches_gagnees += int(match["manches_player1"])
                manches_perdues += int(match["manches_player2"])
            elif match["player2_id"] == player_id:
                manches_gagnees += int(match["manches_player2"])
                manches_perdues += int(match["manches_player1"])

    return manches_gagnees - manches_perdues


def get_tournament_rankings(tournament_id):
    """
    Récupère le classement des joueurs d'un tournoi
    Args:
        tournament_id (int): L'ID du tournoi
    Returns:
        list: Liste des joueurs avec leurs points et différence de manches
    """
    matches = get_matches_by_tournament(tournament_id)

    player_ids = set()
    for match in matches:
        player_ids.add(match["player1_id"])
        player_ids.add(match["player2_id"])

    rankings = []
    for player_id in player_ids:
        player = get_player_by_id(player_id)
        if player:
            points = get_player_tournament_points(player_id, tournament_id)
            diff_manches = get_player_match_difference(player_id, tournament_id)
            rankings.append({
                "player": player,
                "points": points,
                "diff_manches": diff_manches
            })

    rankings.sort(key=lambda x: (x["points"], x["diff_manches"]), reverse=True)

    return rankings


def get_player_global_stats(player_id):
    """
    Calcule les statistiques globales d'un joueur
    Args:
        player_id (int): L'ID du joueur
    Returns:
        dict: Statistiques du joueur
    """
    matches = load_matches()

    total_points = 0.0
    total_matches = 0
    total_diff = 0
    tournaments_participated = set()

    for match in matches:
        if match["player1_id"] == player_id or match["player2_id"] == player_id:
            tournaments_participated.add(match["tournament_id"])

            if match.get("score_player1") is not None and match.get("score_player2") is not None:
                total_matches += 1

                if match["player1_id"] == player_id:
                    total_points += float(match["score_player1"])
                    if match.get("manches_player1") is not None and match.get("manches_player2") is not None:
                        total_diff += int(match["manches_player1"]) - int(match["manches_player2"])
                else:
                    total_points += float(match["score_player2"])
                    if match.get("manches_player1") is not None and match.get("manches_player2") is not None:
                        total_diff += int(match["manches_player2"]) - int(match["manches_player1"])

    return {
        "total_points": total_points,
        "total_matches": total_matches,
        "total_tournaments": len(tournaments_participated),
        "total_diff": total_diff
    }


def get_all_players_global_rankings():
    """
    Récupère le classement global de tous les joueurs
    Returns:
        list: Liste des joueurs avec leurs statistiques globales
    """
    players = load_players()
    rankings = []

    for player in players:
        stats = get_player_global_stats(player["id"])
        rankings.append({
            "player": player,
            "total_points": stats["total_points"],
            "total_matches": stats["total_matches"],
            "total_tournaments": stats["total_tournaments"],
            "total_diff": stats["total_diff"]
        })

    rankings.sort(key=lambda x: (x["total_points"], x["total_diff"]), reverse=True)

    return rankings


def get_tournament_player_stats(tournament_id):
    """
    Récupère les statistiques de tous les joueurs d'un tournoi
    Args:
        tournament_id (int): L'ID du tournoi
    Returns:
        list: Liste des joueurs avec leurs stats, triée alphabétiquement
    """
    matches = get_matches_by_tournament(tournament_id)

    player_ids = set()
    for match in matches:
        player_ids.add(match["player1_id"])
        player_ids.add(match["player2_id"])

    stats = []
    for player_id in player_ids:
        player = get_player_by_id(player_id)
        if player:
            points = get_player_tournament_points(player_id, tournament_id)
            diff = get_player_match_difference(player_id, tournament_id)

            matches_played = 0
            for match in matches:
                if (match["player1_id"] == player_id or match["player2_id"] == player_id) and \
                   match.get("score_player1") is not None and match.get("score_player2") is not None:
                    matches_played += 1

            stats.append({
                "player": player,
                "points": points,
                "matches_played": matches_played,
                "diff": diff
            })

    stats.sort(key=lambda x: (x["player"]["nom"].lower(), x["player"]["prenom"].lower()))

    return stats


if __name__ == "__main__":
    init_database()
