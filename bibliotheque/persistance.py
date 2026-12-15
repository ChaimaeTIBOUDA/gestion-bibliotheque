import json
from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre


def sauvegarder_json(bibliotheque, chemin):
    """Écrit le catalogue dans un fichier JSON."""

    livres_data = [
        {
            "isbn": livre.isbn,
            "titre": livre.titre,
            "auteur": livre.auteur,
            "disponible": livre.disponible
        }
        for livre in bibliotheque.livres
    ]

    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(livres_data, fichier, ensure_ascii=False, indent=4)


def charger_json(chemin):
    """Charge le catalogue depuis un fichier JSON."""

    with open(chemin, encoding="utf-8") as fichier:
        livres_data = json.load(fichier)

    biblio = Bibliotheque()

    for data in livres_data:
        livre = Livre(
            data["isbn"],
            data["titre"],
            data["auteur"]
        )

        if not data["disponible"]:
            livre.emprunter()

        biblio.ajouter(livre)

    return biblio