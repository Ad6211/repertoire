# Mini-projet 1 : Gestion d'un repertoire telephonique

import tkinter as tk



# Fonction permettant de lire les contacts
def lecture():
    repertoire = {}

    try:
        with open("repertoire.txt", "r") as f:
            for ligne in f:
                ligne = ligne.replace("\n", "")

                if ";" in ligne:
                    nom, numero = ligne.split(";", 1)
                    repertoire[nom] = numero

    except FileNotFoundError:
        pass

    return repertoire


# Fonction permettant d'ecrire les contacts
def ecriture(repertoire):
    with open("repertoire.txt", "w") as f:
        for nom in repertoire:
            f.write(nom + ";" + repertoire[nom] + "\n")


# Mode secret 666
def screamer():
    from PIL import Image, ImageTk
    import threading

    fenetre = tk.Tk()
    fenetre.title("Surprise !")
    fenetre.configure(bg="black")
    fenetre.attributes("-fullscreen", True)

    largeur = fenetre.winfo_screenwidth()
    hauteur = fenetre.winfo_screenheight()

    # Chargement de l'image
    try:
        image = Image.open("image.jpg")
        image = image.resize((largeur, hauteur))
        photo = ImageTk.PhotoImage(image)

    except Exception as erreur:
        print("Impossible de charger l'image :", erreur)
        fenetre.destroy()
        return

    # Affichage de l'image
    label = tk.Label(fenetre, image=photo, bg="black")
    label.image = photo
    label.pack(expand=True)

    # Effet sonore Windows
    def son():
        try:
            import winsound

            winsound.Beep(500, 250)
            winsound.Beep(350, 300)
            winsound.Beep(250, 500)

        except Exception:
            print("Son indisponible")

    threading.Thread(target=son, daemon=True).start()

    # Echap pour fermer
    fenetre.bind("<Escape>", lambda event: fenetre.destroy())

    fenetre.mainloop()


# Fonction principale du programme
def menu(number):

    choix = number

    while choix != "0":

        print("\n-----------------------------")
        print("0 - quitter")
        print("1 - ecrire dans le repertoire")
        print("2 - rechercher dans le repertoire")
        print("ne pas mettre 666")
        print("-----------------------------")

        choix = input("Votre choix ? ").strip()

        # Quitter le programme
        if choix == "0":
            print("Au revoir !")

        # Ajouter des contacts
        elif choix == "1":

            repertoire = lecture()

            nom = input("Nom (0 pour terminer) : ")

            while nom != "0":

                numero = input("Telephone : ")

                repertoire[nom] = numero

                ecriture(repertoire)

                print("Contact enregistre !")

                nom = input("Nom (0 pour terminer) : ")

        # Rechercher un contact
        elif choix == "2":

            repertoire = lecture()

            recherche = input("Entrer un nom : ")

            if recherche in repertoire:
                print("Le numero recherche est :",
                      repertoire[recherche])
            else:
                print("Inconnu")

        # Code secret invisible
        elif choix == "666":
            screamer()

        else:
            print("Choix incorrect")


fen = tk.Tk()
fen.title("Répertoire")
fen.state('zoomed')

fen.mainloop()