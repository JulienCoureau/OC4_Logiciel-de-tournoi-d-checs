"""
Contrôleur de base - Classe parente pour tous les contrôleurs
Contient les méthodes communes réutilisables
"""


class BaseController:
    """
    Classe de base pour tous les contrôleurs
    Fournit des méthodes utilitaires communes à tous les contrôleurs
    """

    def __init__(self):
        """Initialise le contrôleur de base"""
        pass

    def attendre_utilisateur(self, message="\nAppuyez sur Entrée pour continuer"):
        """
        Attend que l'utilisateur appuie sur Entrée
        Args:
            message (str): Message à afficher avant d'attendre
        """
        input(message)

    def afficher_message_succes(self, message):
        """
        Affiche un message de succès formaté
        Args:
            message (str): Le message de succès à afficher
        """
        print(f"\n✓ {message}")
        self.attendre_utilisateur()

    def afficher_message_erreur(self, message):
        """
        Affiche un message d'erreur formaté
        Args:
            message (str): Le message d'erreur à afficher
        """
        print(f"\n✗ Erreur : {message}")
        self.attendre_utilisateur()

    def afficher_message_info(self, message):
        """
        Affiche un message d'information formaté
        Args:
            message (str): Le message d'information à afficher
        """
        print(f"\nℹ {message}")

    def afficher_titre(self, titre, largeur=70):
        """
        Affiche un titre encadré
        Args:
            titre (str): Le titre à afficher
            largeur (int): Largeur du cadre
        """
        print("\n" + "=" * largeur)
        print(titre.center(largeur))
        print("=" * largeur)

    def afficher_separateur(self, largeur=70):
        """
        Affiche une ligne de séparation
        Args:
            largeur (int): Largeur de la ligne
        """
        print("-" * largeur)

    def confirmer_action(self, message, defaut=True):
        """
        Demande une confirmation à l'utilisateur
        Args:
            message (str): Message de confirmation
            defaut (bool): Valeur par défaut (True ou False)
        Returns:
            bool: True si l'utilisateur confirme, False sinon
        """
        from InquirerPy import inquirer
        return inquirer.confirm(
            message=message,
            default=defaut
        ).execute()

    def afficher_liste_vide(self, type_element):
        """
        Affiche un message quand une liste est vide
        Args:
            type_element (str): Type d'élément (ex: "joueur", "tournoi", "match")
        """
        print(f"\nAucun {type_element} enregistré")
        self.attendre_utilisateur()
