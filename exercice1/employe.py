class Employe:
    def __init__(self, nom: str, salaire_base: float):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self) -> float:
        # pour un employé standard, pas de bonus
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} perçoit {self.salaire_total()} €"


class Manager(Employe):
    def __init__(self, nom: str, salaire_base: float, prime: float):
        # super() appelle le __init__ de Employe
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self) -> float:
        # salaire de base + prime du manager
        return self.salaire_base + self.prime

    def __str__(self):
        # on ajoute la prime à l'affichage pour que ce soit clair
        return f"{self.nom} (Manager) perçoit {self.salaire_total()} MONEY (dont {self.prime} MONEY de prime)"


class Developpeur(Employe):
    def __init__(self, nom: str, salaire_base: float, technologie: str):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self) -> float:
        # bonus selon la techno : 600 pour Python, sinon 250
        if self.technologie == "Python":
            bonus = 600
        else:
            bonus = 250
        return self.salaire_base + bonus

    def __str__(self):
        return f"{self.nom} (Dev {self.technologie}) perçoit {self.salaire_total()} MONEY"