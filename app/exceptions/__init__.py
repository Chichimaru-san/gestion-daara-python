class DaaraException(RuntimeError):
    """Exception de base de toute l'application Daara."""
    pass

class TalibeIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun talibe pour le matricule : {matricule}")


class TalibeDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Un talibe existe deja avec le matricule : {matricule}")