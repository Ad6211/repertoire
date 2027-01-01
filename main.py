# Mini-projet 1 : Gestion d'un repertoire telephonique

# importation des modules nécessaires
import tkinter as tk
from pathlib import Path
import json
import threading
import sys
from tkinter import messagebox
from playsound import playsound
from PIL import Image, ImageTk
from mutagen.mp3 import MP3
def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / relative_path

# Initialisation du répertoire
if getattr(sys, "frozen", False):
    repertoire = Path(sys.executable).parent / "repertoire.json"
else:
    repertoire = Path(__file__).resolve().parent / "repertoire.json"

# Création du fichier s'il n'existe pas
if not repertoire.exists():
    repertoire.write_text("{}", encoding="utf-8")

# Chargement des contacts
with open(repertoire, "r", encoding="utf-8") as f:
    contacts = json.load(f)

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


# Mode caché pseudo-screamer
def screamer():
    fenetre = tk.Toplevel(fen)
    fenetre.title("Surprise !")
    fenetre.configure(bg="black")
    fenetre.attributes("-fullscreen", True)

    largeur = fenetre.winfo_screenwidth()
    hauteur = fenetre.winfo_screenheight()

    # Dossier des ressources
    dossier = resource_path("666!interdit")

    # Récupérer les images
    extensions = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

    images = sorted([
        fichier for fichier in dossier.iterdir()
        if fichier.suffix.lower() in extensions
    ])

    if not images:
        print("Aucune image trouvée.")
        fenetre.destroy()
        return

    # Récupérer la durée du MP3
    fichier_son = dossier / "son.mp3"

    try:
        duree = MP3(fichier_son).info.length
    except Exception as erreur:
        print("Impossible de lire la durée du son :", erreur)
        fenetre.destroy()
        return

    # Affichage des images
    label = tk.Label(fenetre, bg="black")
    label.pack(expand=True, fill="both")

    index = 0

    def afficher_image():
        nonlocal index

        if not fenetre.winfo_exists():
            return

        chemin = images[index]

        try:
            image = Image.open(chemin).convert("RGB")
            image = image.resize((largeur, hauteur))
            photo = ImageTk.PhotoImage(image, master=fenetre)

            label.config(image=photo)
            label.image = photo

        except Exception as erreur:
            print("Erreur image :", erreur)

        index = (index + 1) % len(images)

        fenetre.after(1000, afficher_image)

    # Lecture de la musique
    def son():
        try:
            playsound(str(fichier_son))
        except Exception as erreur:
            print("Son indisponible :", erreur)

    thread_son = threading.Thread(target=son, daemon=True)
    thread_son.start()

    # Fermer à la fin de la durée du MP3
    def fermer():
        if fenetre.winfo_exists():
            fenetre.destroy()

    fenetre.after(int(duree * 1000), fermer)

    # Démarrer le défilement
    afficher_image()

    # Fermeture manuelle
    fenetre.bind("<Escape>", lambda event: fermer())


# Fenetre principale initialisation
fen = tk.Tk()
fen.title("Répertoire")
fen.state('zoomed')
fen.iconbitmap(default=str(resource_path("icon.ico")))

icone = ImageTk.PhotoImage(
    Image.open(resource_path("icon.ico")).resize((256, 256))
)
fen.iconphoto(True, icone)
fen._icone = icone

# Listebox et label pour afficher les contacts et les résultats
liste = tk.Listbox(fen, font=("Arial", 12), width=50, height=10)
resultat = tk.Label(fen, text="", font=("Arial", 12))

# fonctions de l'interface
def add_contact(contact):
    if ":" in contact:
        nom, numero = contact.split(":", 1)
        nom = nom.strip()
        numero = numero.strip()

        contacts[nom] = numero

        with open(repertoire, "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=4)

        # Actualiser toute la liste
        liste.delete(0, tk.END)

        for n, num in contacts.items():
            liste.insert(tk.END, f"{n} : {num}")

        print(f"Contact ajouté ou modifié : {nom} - {numero}")
        resultat.config(text=f"Contact ajouté ou modifié avec succès : {nom} - {numero}")

    else:
        print("Format incorrect. Utilisez 'nom:numero'.")

def custom_command(command):
    if command == "help":
        resultat.config(text="""Commandes disponibles : 
        - help : affiche l'aide
        - list : affiche la liste des contacts
        - clear : supprime tous les contacts
        - !!! ne pas entrer 666 !!!""")
    elif command == "list":
        if contacts:
            resultat.config(
                text="Liste des contacts :\n" +
                "\n".join(f"{nom} : {numero}" for nom, numero in contacts.items())
            )
        else:
            print("Aucun contact dans le répertoire.")
            resultat.config(text="Aucun contact dans le répertoire.")
    elif command == "clear":
        if messagebox.askyesno("Confirmation", "Supprimer tous les contacts ?"):
            contacts.clear()
            liste.delete(0, tk.END)
            with open(repertoire, "w", encoding="utf-8") as f:
                json.dump(contacts, f, ensure_ascii=False, indent=4)
            resultat.config(text="Tous les contacts ont été supprimés.")
            print("Tous les contacts ont été supprimés.")
    elif command == "666":
        screamer()
    else:
        resultat.config(text="Commande inconnue. Tapez 'help' pour l'aide.")

def search(element):
    element = element.strip()

    if element in contacts:
        resultat.config(text=f"Le numéro recherché est : {contacts[element]}")
    else:
        resultat.config(text="Aucun contact de ce nom dans le répertoire.")

# Interface graphique
Title = tk.Label(fen, text="Répertoire téléphonique", font=("Arial", 24))
Title.pack(pady=(50, 0))
description = tk.Label(fen, text="""
3 possibilités : ajouter, rechercher, commande personnalisée.
1 : Rechercher (entrez un nom pour obtenir le numéro)
2 : Ajouter (entrez un nom:numéro pour l'ajouter au répertoire)
3 : Commande personnalisée (plusieurs commandes : 
        - help : affiche l'aide
        - list : affiche la liste des contacts
        - clear : supprime tous les contacts
        - !!! ne pas entrer 666 !!!)
""", font=("Arial", 12))
description.pack(pady=0)

frame = tk.Frame(fen)
frame.pack(pady=20)

# Inputs
inpt = tk.Entry(frame, font=("Arial", 14))
inpt.grid(row=0, column=0, padx=5, pady=3, sticky="ew")

inpt2 = tk.Entry(frame, font=("Arial", 14))
inpt2.grid(row=0, column=1, padx=5, pady=3, sticky="ew")

inpt3 = tk.Entry(frame, font=("Arial", 14))
inpt3.grid(row=0, column=2, padx=5, pady=3, sticky="ew")

# Boutons
tk.Button(frame, text="Rechercher", command=lambda: search(inpt.get()), font=("Arial", 12)).grid(
    row=1, column=0, padx=5, pady=3, sticky="ew"
)

tk.Button(frame, text="Ajouter (name:numero)", command=lambda: add_contact(inpt2.get()), font=("Arial", 12)).grid(
    row=1, column=1, padx=5, pady=3, sticky="ew"
)

tk.Button(frame, text="Commande personnalisée", command=lambda: custom_command(inpt3.get()), font=("Arial", 12)).grid(
    row=1, column=2, padx=5, pady=3, sticky="ew"
)

# Exécuter la commande associée à chaque entrée avec Entrée

inpt.bind("<Return>", lambda event: search(inpt.get()))

inpt2.bind("<Return>", lambda event: add_contact(inpt2.get()))

inpt3.bind("<Return>", lambda event: custom_command(inpt3.get()))

# Colonnes de même largeur
for i in range(3):
    frame.grid_columnconfigure(i, weight=1, uniform="col")
resultat.pack(pady=10)
liste.pack(pady=10)

# entrer les contacts dans la listebox
for nom, numero in contacts.items():
    liste.insert(tk.END, f"{nom} : {numero}")

# Lancer la boucle principale de l'interface
fen.mainloop()