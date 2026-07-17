<<<<<<< HEAD


class DaaraException(RuntimeError):
    """Exception de base de toute l'application Daara."""
    pass


# ---------- Maitre ----------
class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun maitre pour le matricule : {matricule}")
=======
class DaaraException(RuntimeError):
    pass



class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun maître pour le matricule : {matricule}")
>>>>>>> origin/Vyjin


class MaitreDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
<<<<<<< HEAD
        super().__init__(f"Un maitre existe deja avec le matricule : {matricule}")


# ---------- Classe ----------
class ClasseIntrouvableException(DaaraException):
    def __init__(self, code: str):
        super().__init__(f"Aucune classe pour le code : {code}")


class ClasseDejaExistanteException(DaaraException):
    def __init__(self, code: str):
        super().__init__(f"Une classe existe deja avec le code : {code}")


# ---------- Talibe ----------
class TalibeIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun talibe pour le matricule : {matricule}")


class TalibeDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Un talibe existe deja avec le matricule : {matricule}")


# ---------- Progression ----------
class ProgressionIntrouvableException(DaaraException):
    def __init__(self, progression_id):
        super().__init__(f"Aucune progression trouvee pour l'id : {progression_id}")


class ProgressionInvalideException(DaaraException):
    def __init__(self, message: str = "Progression invalide."):
        super().__init__(message)


# ---------- Regle commune ----------
class SuppressionImpossibleException(DaaraException):
    """
    Levee quand on tente de supprimer une entite qui possede
    encore des enregistrements lies (ex: maitre avec des classes,
    classe avec des talibes).
    """
    def __init__(self, message: str = "Suppression impossible : des elements sont encore rattaches."):
        super().__init__(message)
=======
        super().__init__(f"Un maître existe déjà avec le matricule : {matricule}")



class SuppressionImpossibleException(DaaraException):
    def __init__(self, message: str):
        super().__init__(message)


class ProgressionIntrouvableException(DaaraException):
    def __init__(self, id):
        super().__init__(f"Aucune progression trouvée pour l'id : {id}")


class ProgressionInvalideException(DaaraException):
    def __init__(self, message: str):
        super().__init__(message)

>>>>>>> origin/Vyjin
