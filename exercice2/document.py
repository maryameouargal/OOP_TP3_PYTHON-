class Document:
    def __init__(self, titre: str, annee: int):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        # affichage par défaut, pour un document générique
        print(f"Document : {self.titre} ({self.annee})")


class Livre(Document):
    def __init__(self, titre: str, annee: int, auteur: str):
        # on récupère le titre et l'année du parent
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        # redéfinition pour un livre
        print(f"Livre : '{self.titre}' écrit par {self.auteur} en {self.annee}")


class Magazine(Document):
    def __init__(self, titre: str, annee: int, numero: int):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        # redéfinition pour un magazine
        print(f"Magazine : '{self.titre}' n°{self.numero} paru en {self.annee}")