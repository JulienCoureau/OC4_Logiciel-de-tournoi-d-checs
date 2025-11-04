"""
Modèle de données pour un joueur d'échecs.
"""


class Joueur:
    """Représente un joueur d'échecs avec ses informations personnelles et son classement."""

    def __init__(
        self,
        joueur_id,
        nom,
        prenom,
        date_naissance,
        identifiant_national,
        classement=0
    ):
        """
        Initialise un joueur.

        Args:
            joueur_id (int): Identifiant unique du joueur
            nom (str): Nom de famille du joueur
            prenom (str): Prénom du joueur
            date_naissance (str): Date de naissance au format JJ/MM/AAAA
            identifiant_national (str): Identifiant national d'échecs (format AB12345)
            classement (int): Classement Elo du joueur (par défaut 0)
        """
        self.id = joueur_id
        self.nom = nom
        self.prenom = prenom
        self.date_naissance = date_naissance
        self.identifiant_national = identifiant_national
        self.classement = classement

    def to_dict(self):
        """
        Convertit l'instance en dictionnaire pour la sérialisation JSON.

        Returns:
            dict: Représentation du joueur sous forme de dictionnaire
        """
        return {
            "id": self.id,
            "nom": self.nom,
            "prenom": self.prenom,
            "date_naissance": self.date_naissance,
            "identifiant_national": self.identifiant_national,
            "classement": self.classement
        }

    @classmethod
    def from_dict(cls, data):
        """
        Crée une instance de Joueur à partir d'un dictionnaire.

        Args:
            data (dict): Dictionnaire contenant les données du joueur

        Returns:
            Joueur: Instance de Joueur créée à partir des données
        """
        return cls(
            joueur_id=data["id"],
            nom=data["nom"],
            prenom=data["prenom"],
            date_naissance=data["date_naissance"],
            identifiant_national=data["identifiant_national"],
            classement=data.get("classement", 0)
        )

    def __repr__(self):
        """Représentation textuelle du joueur pour le débogage."""
        return (
            f"Joueur(id={self.id}, nom='{self.nom}', prenom='{self.prenom}', "
            f"classement={self.classement})"
        )

    def __str__(self):
        """Représentation textuelle du joueur pour l'affichage."""
        return f"{self.prenom} {self.nom} (ID: {self.identifiant_national}, Classement: {self.classement})"
