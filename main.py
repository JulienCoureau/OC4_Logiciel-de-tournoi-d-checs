from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  # noqa: E402
from lib.data_base import (  # noqa: E402
    init_database,
    load_tournaments,
    load_players,
    load_matches,
    get_rounds_by_tournament
)
from controllers.joueur_controller import JoueurController  # noqa: E402
from controllers.tournoi_controller import TournoiController  # noqa: E402
from controllers.match_controller import MatchController  # noqa: E402
from controllers.tour_controller import TourController  # noqa: E402
from controllers.rapport_controller import RapportController  # noqa: E402


def menu_principal():
    init_database()

    joueur_ctrl = JoueurController()
    tournoi_ctrl = TournoiController()
    match_ctrl = MatchController()
    tour_ctrl = TourController()
    rapport_ctrl = RapportController()

    while True:
        choix = inquirer.select(
            message="Menu principal - utilisez les flèches",
            choices=[
                Choice(value="Tournois", name="1 - Tournois"),
                Choice(value="Joueurs", name="2 - Joueurs"),
                Choice(value="Rapports", name="3 - Rapports"),
                Separator(),
                Choice(value="Quitter", name="0 - Quitter"),
            ],
            default="menu1",
        ).execute()

        if choix == "Tournois":
            sous_menu_tournois(tournoi_ctrl, match_ctrl, tour_ctrl)
        elif choix == "Joueurs":
            sous_menu_joueurs(joueur_ctrl)
        elif choix == "Rapports":
            sous_menu_rapports(rapport_ctrl)
        elif choix == "Quitter":
            print("Au revoir !")
            break


def sous_menu_tournois(tournoi_ctrl, match_ctrl, tour_ctrl):
    while True:
        choix = inquirer.select(
            message="Menu Tournois - utilisez les flèches",
            choices=[
                Choice(value="Creer un tournois", name="1 - Creer un tournois"),
                Choice(value="liste tournois", name="2 - Listes tournois"),
                Separator(),
                Choice(value="Retour", name="0 - Retour"),
            ],
            default="Creer",
        ).execute()

        if choix == "Creer un tournois":
            tournoi_ctrl.creer_tournois()
        elif choix == "liste tournois":
            sous_menu_liste_tournois(tournoi_ctrl, match_ctrl, tour_ctrl)
        elif choix == "Retour":
            break


def sous_menu_liste_tournois(tournoi_ctrl, match_ctrl, tour_ctrl):
    while True:
        tournaments = load_tournaments()

        if not tournaments:
            print("Aucun tournois disponible, créez-en un")
            input("Appuyez sur Entrée pour continuer")
            break

        choices = []
        for i, tournoi in enumerate(tournaments, 1):
            choices.append(
                Choice(
                    value=tournoi["id"],
                    name=f"{i} - {tournoi['nom']} ({tournoi['date_debut']} - {tournoi['lieu']})"
                )
            )

        choices.append(Separator())
        choices.append(Choice(value="Retour", name="0 - Retour"))

        choix = inquirer.select(
            message="Listes des tournois - Utiliser les flèches",
            choices=choices,
            default=tournaments[0]["id"] if tournaments else "Retour",
        ).execute()

        if choix == "Retour":
            break
        else:
            sous_menu_liste_match(choix, tournoi_ctrl, match_ctrl, tour_ctrl)


def sous_menu_liste_match(tournament_id, tournoi_ctrl, match_ctrl, tour_ctrl):
    tournaments = load_tournaments()
    tournoi = next((t for t in tournaments if t["id"] == tournament_id), None)

    if not tournoi:
        print("Tournoi introuvable")
        input("Appuyez sur Entrée pour continuer")
        return

    while True:
        rounds = get_rounds_by_tournament(tournament_id)

        choices = []

        if rounds:
            for round_data in rounds:
                choices.append(Separator(f"=== {round_data['nom']} ==="))

                matches = [m for m in load_matches() if m.get("round_id") == round_data["id"]]
                players = load_players()

                for match in matches:
                    player1 = next((p for p in players if p["id"] == match["player1_id"]), None)
                    player2 = next((p for p in players if p["id"] == match["player2_id"]), None)

                    player1_name = f"{player1['prenom']} {player1['nom']}" if player1 else "Joueur inconnu"
                    player2_name = f"{player2['prenom']} {player2['nom']}" if player2 else "Joueur inconnu"

                    player1_couleur = "⚪" if match.get("player1_blanc", True) else "⚫"
                    player2_couleur = "⚫" if match.get("player1_blanc", True) else "⚪"

                    score_display = ""
                    if match.get("manches_player1") is not None and match.get("manches_player2") is not None:
                        score_display = f" - score : {match['manches_player1']} - {match['manches_player2']}"
                    else:
                        score_display = " - Pas encore de résultat"

                    match_display = (f"{player1_name} {player1_couleur} vs "
                                     f"{player2_couleur} {player2_name}{score_display}")
                    choices.append(
                        Choice(
                            value=match["id"],
                            name=match_display
                        )
                    )

        choices.append(Separator())
        choices.append(Choice(value="Classement", name="Voir le classement"))
        choices.append(Choice(value="AjouterJoueurs", name="Ajouter des joueurs"))
        choices.append(Choice(value="Poules", name="Créer les poules"))
        choices.append(Choice(value="NouveauTour", name="Générer un nouveau tour"))
        choices.append(Choice(value="Retour", name="0 - Retour"))

        choix = inquirer.select(
            message=f"Tournoi '{tournoi['nom']}' - utilisez les flèches",
            choices=choices,
            default="Poules" if not rounds else rounds[0]["id"],
        ).execute()

        if choix == "Retour":
            break
        elif choix == "Classement":
            tournoi_ctrl.afficher_classement_tournoi(tournament_id)
        elif choix == "AjouterJoueurs":
            tournoi_ctrl.ajouter_joueurs_tournoi(tournament_id)
        elif choix == "Poules":
            tour_ctrl.creer_poules(tournament_id)
        elif choix == "NouveauTour":
            tour_ctrl.generer_nouveau_tour(tournament_id)
        else:
            match_ctrl.gerer_score_match(choix)


def sous_menu_joueurs(joueur_ctrl):
    while True:
        choix = inquirer.select(
            message="Menu joueurs - utilisez les flèches ou tapez un numéro correspondant",
            choices=[
                Choice(value="Ajouter un joueur", name="1 - Ajouter un joueur"),
                Choice(value="liste joueurs", name="2 - Listes joueurs"),
                Separator(),
                Choice(value="Retour", name="0 - Retour"),
            ],
            default="Ajouter",
        ).execute()

        if choix == "Ajouter un joueur":
            joueur_ctrl.creer_joueur()
        elif choix == "liste joueurs":
            joueur_ctrl.afficher_liste_joueurs()
        elif choix == "Retour":
            break


def sous_menu_rapports(rapport_ctrl):
    """Menu des rapports avec deux sections: Tournois et Joueurs"""
    while True:
        choix = inquirer.select(
            message="Menu Rapports - utilisez les flèches",
            choices=[
                Choice(value="tournois", name="1 - Rapports Tournois"),
                Choice(value="joueurs", name="2 - Rapports Joueurs"),
                Separator(),
                Choice(value=None, name="Retour")
            ]
        ).execute()

        if choix is None:
            return
        elif choix == "tournois":
            rapport_ctrl.rapport_tournois_liste()
        elif choix == "joueurs":
            rapport_ctrl.rapport_joueurs_global()


if __name__ == "__main__":
    menu_principal()
