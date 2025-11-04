"""
Module de validation des données
Contient les fonctions et classes de validation pour les différents champs
"""
import re
from datetime import datetime
from prompt_toolkit.validation import Validator, ValidationError


class NomValidator(Validator):
    """Validateur pour les noms et prénoms"""

    def validate(self, document):
        text = document.text

        if not text:
            raise ValidationError(
                message="Le nom ne peut pas être vide",
                cursor_position=len(text)
            )

        if len(text) < 2:
            raise ValidationError(
                message="Le nom doit contenir au moins 2 caractères",
                cursor_position=len(text)
            )

        pattern = r"^[a-zA-ZÀ-ÿ\s\-']+$"
        if not re.match(pattern, text):
            raise ValidationError(
                message="Le nom ne peut contenir que des lettres, espaces, tirets et apostrophes",
                cursor_position=len(text)
            )


class DateValidator(Validator):
    """Validateur pour les dates au format AAAA-MM-JJ"""

    def validate(self, document):
        text = document.text

        if not text:
            raise ValidationError(
                message="La date ne peut pas être vide",
                cursor_position=len(text)
            )

        pattern = r'^\d{4}-\d{2}-\d{2}$'
        if not re.match(pattern, text):
            raise ValidationError(
                message="Format invalide. Utilisez AAAA-MM-JJ (exemple: 2024-01-15)",
                cursor_position=len(text)
            )

        try:
            datetime.strptime(text, '%Y-%m-%d')
        except ValueError:
            raise ValidationError(
                message="Date invalide. Vérifiez le jour et le mois",
                cursor_position=len(text)
            )


class IdentifiantNationalValidator(Validator):
    """Validateur pour l'identifiant national d'échecs (AB12345)"""

    def validate(self, document):
        text = document.text

        if not text:
            raise ValidationError(
                message="L'identifiant ne peut pas être vide",
                cursor_position=len(text)
            )

        pattern = r'^[A-Za-z]{2}\d{5}$'
        if not re.match(pattern, text):
            raise ValidationError(
                message="Format invalide. Utilisez 2 lettres + 5 chiffres (exemple: AB12345)",
                cursor_position=len(text)
            )


class ScoreValidator(Validator):
    """Validateur pour les scores (nombres entiers positifs)"""

    def validate(self, document):
        text = document.text

        if not text:
            raise ValidationError(
                message="Le score ne peut pas être vide",
                cursor_position=len(text)
            )

        if not text.isdigit():
            raise ValidationError(
                message="Le score doit être un nombre entier (0, 1, 2, etc.)",
                cursor_position=len(text)
            )

        score = int(text)
        if score < 0:
            raise ValidationError(
                message="Le score ne peut pas être négatif",
                cursor_position=len(text)
            )


def valider_date(date_str):
    """Valide qu'une date est au format AAAA-MM-JJ"""
    if not date_str:
        return "La date ne peut pas être vide"

    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, date_str):
        return "Format invalide. Utilisez AAAA-MM-JJ (exemple: 2024-01-15)"

    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return "Date invalide. Vérifiez le jour et le mois"


def valider_nom(nom):
    """Valide qu'un nom contient uniquement des lettres, espaces et tirets"""
    if not nom:
        return "Le nom ne peut pas être vide"

    if len(nom) < 2:
        return "Le nom doit contenir au moins 2 caractères"

    pattern = r"^[a-zA-ZÀ-ÿ\s\-']+$"
    if not re.match(pattern, nom):
        return "Le nom ne peut contenir que des lettres, espaces, tirets et apostrophes"

    return True


def valider_prenom(prenom):
    """Valide qu'un prénom contient uniquement des lettres, espaces et tirets"""
    return valider_nom(prenom)


def valider_score(score_str):
    """Valide qu'un score est un nombre entier positif ou 0"""
    if not score_str:
        return "Le score ne peut pas être vide"

    if not score_str.isdigit():
        return "Le score doit être un nombre entier (0, 1, 2, etc.)"

    score = int(score_str)
    if score < 0:
        return "Le score ne peut pas être négatif"

    return True


def valider_identifiant_national(identifiant):
    """Valide qu'un identifiant national d'échecs est au format AB12345"""
    if not identifiant:
        return "L'identifiant ne peut pas être vide"

    pattern = r'^[A-Z]{2}\d{5}$'
    if not re.match(pattern, identifiant.upper()):
        return "Format invalide. Utilisez 2 lettres + 5 chiffres (exemple: AB12345)"

    return True


def formater_date(date_str):
    """Formate une date au format AAAA-MM-JJ"""
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%Y-%m-%d')
    except ValueError:
        return None


def formater_nom(nom):
    """Formate un nom (première lettre en majuscule, reste en minuscule)"""
    return nom.strip().title()


def formater_identifiant_national(identifiant):
    """Formate un identifiant national en majuscules"""
    return identifiant.strip().upper()
