from employe import Employe, Manager, Developpeur

print(" Fiche de paie de l'entreprise ")

# 1) Création des employés
employe_standard = Employe("Marcus", 1800)
manager = Manager("Rina", 3000, 900)
dev_python = Developpeur("Brandon", 2400, "Python")
dev_java = Developpeur("Landon", 2400, "Java")

# 2) On les met tous dans une liste (polymorphisme)
equipe = [employe_standard, manager, dev_python, dev_java]

# 3) On affiche chaque salaire
for personne in equipe:
    print(personne)

# 4) Vérification que l'héritage fonctionne bien
print("\nVérifications")
print(f"Le manager est-il un Employe ? {isinstance(manager, Employe)}")
print(f"Le développeur Python a-t-il une prime de 600 MONEY ? {dev_python.salaire_total() - dev_python.salaire_base == 600}")