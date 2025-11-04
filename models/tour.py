"""
Modèle de données pour un tour (round) d'un tournoi d'échecs.
"""


class Tour:
    """Représente un tour (round) dans un tournoi d'échecs."""

    def __init__(
        self,
        tour_id,
        tournament_id,
        round_number,
        nom,
        date_debut=None,
        date_fin=None,
        match_ids=None
    ):
        """
        Initialise un tour.

        Args:
            tour_id (int): Identifiant unique du tour
            tournament_id (int): ID du tournoi
            round_number (int): Numéro du tour
            nom (str): Nom du tour (ex: "Tour 1", "Poule A")
            date_debut (str): Date et heure de début
            date_fin (str): Date et heure de fin
            match_ids (list): Liste des IDs des matchs du tour
        """
        self.id = tour_id
        self.tournament_id = tournament_id
        self.round_number = round_number
        self.nom = nom
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.match_ids = match_ids if match_ids is not None else []

    def to_dict(self):
        """
        Convertit l'instance en dictionnaire pour la sérialisation JSON.

        Returns:
            dict: Représentation du tour sous forme de dictionnaire
        """
        return {
            "id": self.id,
            "tournament_id": self.tournament_id,
            "round_number": self.round_number,
            "nom": self.nom,
            "date_debut": self.date_debut,
            "date_fin": self.date_fin,
            "match_ids": self.match_ids
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crée une instance de Tour à partir d'un dictionnaire.

        Args:
            data (dict): Dictionnaire contenant les données du tour

        Returns:
            Tour: Instance de Tour créée à partir des données
        """
        return cls(
            tour_id=data["id"],
            tournament_id=data["tournament_id"],
            round_number=data.get("round_number", data["id"]),
            nom=data["nom"],
            date_debut=data.get("date_debut"),
            date_fin=data.get("date_fin"),
            match_ids=data.get("match_ids", [])
        )

    def ajouter_match(self, match_id):
        """
        Ajoute un match au tour.

        Args:
            match_id (int): ID du match à ajouter
        """
        if match_id not in self.match_ids:
            self.match_ids.append(match_id)

    def __repr__(self):
        """Représentation textuelle du tour pour le débogage."""
        return (
            f"Tour(id={self.id}, nom='{self.nom}', tournament_id={self.tournament_id}, "
            f"matchs={len(self.match_ids)})"
        )

    def __str__(self):
        """Représentation textuelle du tour pour l'affichage."""
        return f"{self.nom} (Tour #{self.round_number}) - {len(self.match_ids)} matchs"
