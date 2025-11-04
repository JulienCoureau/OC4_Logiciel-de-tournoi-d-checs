"""
Modèle de données pour un match d'échecs.
"""


class Match:
    """Représente un match entre deux joueurs dans un tournoi."""

    def __init__(
        self,
        match_id,
        tournament_id,
        round_id,
        player1_id,
        player2_id,
        score_player1=None,
        score_player2=None,
        manches_player1=None,
        manches_player2=None
    ):
        """
        Initialise un match.

        Args:
            match_id (int): Identifiant unique du match
            tournament_id (int): ID du tournoi
            round_id (int): ID du tour
            player1_id (int): ID du premier joueur
            player2_id (int): ID du deuxième joueur
            score_player1 (float): Score du joueur 1 (0, 0.5, ou 1)
            score_player2 (float): Score du joueur 2 (0, 0.5, ou 1)
            manches_player1 (int): Nombre de manches gagnées par le joueur 1
            manches_player2 (int): Nombre de manches gagnées par le joueur 2
        """
        self.id = match_id
        self.tournament_id = tournament_id
        self.round_id = round_id
        self.player1_id = player1_id
        self.player2_id = player2_id
        self.score_player1 = score_player1
        self.score_player2 = score_player2
        self.manches_player1 = manches_player1
        self.manches_player2 = manches_player2

    def to_dict(self):
        """
        Convertit l'instance en dictionnaire pour la sérialisation JSON.

        Returns:
            dict: Représentation du match sous forme de dictionnaire
        """
        return {
            "id": self.id,
            "tournament_id": self.tournament_id,
            "round_id": self.round_id,
            "player1_id": self.player1_id,
            "player2_id": self.player2_id,
            "score_player1": self.score_player1,
            "score_player2": self.score_player2,
            "manches_player1": self.manches_player1,
            "manches_player2": self.manches_player2
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crée une instance de Match à partir d'un dictionnaire.

        Args:
            data (dict): Dictionnaire contenant les données du match

        Returns:
            Match: Instance de Match créée à partir des données
        """
        return cls(
            match_id=data["id"],
            tournament_id=data["tournament_id"],
            round_id=data["round_id"],
            player1_id=data["player1_id"],
            player2_id=data["player2_id"],
            score_player1=data.get("score_player1"),
            score_player2=data.get("score_player2"),
            manches_player1=data.get("manches_player1"),
            manches_player2=data.get("manches_player2")
        )

    def est_termine(self):
        """
        Vérifie si le match est terminé.

        Returns:
            bool: True si le match a des scores, False sinon
        """
        return self.score_player1 is not None and self.score_player2 is not None

    def __repr__(self):
        """Représentation textuelle du match pour le débogage."""
        return (
            f"Match(id={self.id}, joueur1={self.player1_id}, joueur2={self.player2_id}, "
            f"scores={self.score_player1}-{self.score_player2})"
        )

    def __str__(self):
        """Représentation textuelle du match pour l'affichage."""
        if self.est_termine():
            return (
                f"Match #{self.id}: Joueur {self.player1_id} vs Joueur {self.player2_id} "
                f"({self.score_player1} - {self.score_player2})"
            )
        return f"Match #{self.id}: Joueur {self.player1_id} vs Joueur {self.player2_id} (En attente)"
