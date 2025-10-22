
while True:
    print("--- MENU ---")
    print("1. Ajouter un film")
    print("2. Afficher la liste des films")
    print("3. Modifier un titre de film")
    print("4. Supprimer un titre de film")
    print("5. Quitter")

    choix = input("Faites votre choix: ")
    if choix == "1":
        ajouter_film = input("Saisir le nom du film : ")
        with open("eleves.txt", "a+") as f:
            f.seek(0)
            contenu = f.read()
            if contenu != "":
                f.write("\n")
            f.write(ajouter_film)
        print("--- Film ajoute ---")
    elif choix == "2":
        print("--- Liste des films ---")
        with open("eleves.txt", "r") as f:
            for i, ligne in enumerate(f, start=1):
                print(f"{i}. {ligne.strip()}")
    elif choix == "3":
        print("--- Liste des films avant modification ---")
        with open("eleves.txt", "r") as f:
            liste_film = [ligne.strip() for ligne in f.readlines()]

        for i, film in enumerate(liste_film, start=1):
            print(f"{i}. {film}")

        titre_modifier = int(input("Saisir le numero du film a modifier : "))
        index = titre_modifier -1
        if 0 <= index < len(liste_film):
            nouveau_titre  = input("Saisir le nouveau titre : ")
            liste_film[index] = nouveau_titre + "\n"
            print("succes")
        else:
            print("numero invalide")

        with open("eleves.txt", "w") as f:
            for film in liste_film:
                f.write(film)
    elif choix == "4":
        print("--- Liste des films avant suppression ---")
        with open("eleves.txt", "r") as f:
            liste_film = [ligne.strip() for ligne in f.readlines()]
        for i, film in enumerate(liste_film, start=1):
            print(f"{i}. {film}")
        titre_supprimer = int(input("Saisir le numero du film a supprimer : "))
        index = titre_supprimer - 1
        if 0 <= index < len(liste_film):
            liste_film.pop(index)
        with open("eleves.txt", "w") as f:
            for film in liste_film:
                f.write(film + "\n")
    elif choix == "5":
        break

