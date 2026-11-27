from document import Document, Livre, Magazine

print(" Inventaire de la bibliothèque ")

# 1) Création d'une collection mixte
rayon = [
    Livre("GOD OF MALICS ", 2021, "RINA KENT"),
    Magazine("VOGUE", 2024, 120),
    Livre("OFF CAMPUS", 2022, "Brandon KENT"),
    Document("Manuel interne", 2023) 
]
# 2) Boucle polymorphique
for item in rayon:
    item.afficher()

# 3) Vérification de l'héritage
print("\n Vérifications ")
print(f"Le livre est-il un document ? {isinstance(rayon[0], Document)}")
print(f"Le magazine est-il un livre ? {isinstance(rayon[1], Livre)}")