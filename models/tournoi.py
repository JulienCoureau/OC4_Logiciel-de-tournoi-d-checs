"""
Modèle de données pour un tournoi d'échecs.
"""


class Tournoi:
    """Représente un tournoi d'échecs avec ses informations et participants."""

    def __init__(
        self,
        tournoi_id,
        nom,
        lieu,
        date_debut,
        date_fin,
        nombre_tours=4,
        tour_actuel=0,
        description="",
        joueurs_ids=None
    ):
        """
        Initialise un tournoi.

        Args:
            tournoi_id (int): Identifiant unique du tournoi
            nom (str): Nom du tournoi
            lieu (str): Lieu du tournoi
            date_debut (str): Date de début au format JJ/MM/AAAA
            date_fin (str): Date de fin au format JJ/MM/AAAA
            nombre_tours (int): Nombre de tours du tournoi (par défaut 4)
            tour_actuel (int): Numéro du tour en cours (par défaut 0)
            description (str): Description du tournoi
            joueurs_ids (list): Liste des IDs des joueurs participants
        """
        self.id = tournoi_id
        self.nom = nom
        self.lieu = lieu
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.nombre_tours = nombre_tours
        self.tour_actuel = tour_actuel
        self.description = description
        self.joueurs_ids = joueurs_ids if joueurs_ids is not None else []

    def to_dict(self):
        """
        Convertit l'instance en dictionnaire pour la sérialisation JSON.

        Returns:
            dict: Représentation du tournoi sous forme de dictionnaire
        """
        return {
            "id": self.id,
            "nom": self.nom,
            "lieu": self.lieu,
            "date_debut": self.date_debut,
            "date_fin": self.date_fin,
            "nombre_tours": self.nombre_tours,
            "tour_actuel": self.tour_actuel,
            "description": self.description,
            "joueurs_ids": self.joueurs_ids
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crée une instance de Tournoi à partir d'un dictionnaire.

        Args:
            data (dict): Dictionnaire contenant les données du tournoi

        Returns:
            Tournoi: Instance de Tournoi créée à partir des données
        """
        return cls(
            tournoi_id=data["id"],
            nom=data["nom"],
            lieu=data["lieu"],
            date_debut=data["date_debut"],
            date_fin=data["date_fin"],
            nombre_tours=data.get("nombre_tours", 4),
            tour_actuel=data.get("tour_actuel", 0),
            description=data.get("description", ""),
            joueurs_ids=data.get("joueurs_ids", [])
        )

    def ajouter_joueur(self, joueur_id):
        """
        Ajoute un joueur au tournoi.

        Args:
            joueur_id (int): ID du joueur à ajouter
        """
        if joueur_id not in self.joueurs_ids:
            self.joueurs_ids.append(joueur_id)

    def __repr__(self):
        """Représentation textuelle du tournoi pour le débogage."""
        return (
            f"Tournoi(id={self.id}, nom='{self.nom}', lieu='{self.lieu}', "
            f"tours={self.tour_actuel}/{self.nombre_tours})"
        )

    def __str__(self):
        """Représentation textuelle du tournoi pour l'affichage."""
        return f"{self.nom} - {self.lieu} ({self.date_debut} au {self.date_fin})"
