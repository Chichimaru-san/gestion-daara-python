class DaaraException(RuntimeError):
    pass



class MaitreIntrouvableException(DaaraException):
    def __init__(self, matricule: str):
        super().__init__(f"Aucun maître pour le matricule : {matricule}")


class MaitreDejaExistantException(DaaraException):
    def __init__(self, matricule: str):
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

