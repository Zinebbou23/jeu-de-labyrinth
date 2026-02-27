import random
from collections import deque
#1
def initialiser_labyrinthe(largeur, hauteur):
    # Crée une grille de labyrinthe initialisée avec tous les murs
    return [[[True, True, True, True] for _ in range(hauteur)] for _ in range(largeur)]

largeur, hauteur = 5, 5
labyrinthe = initialiser_labyrinthe(largeur, hauteur)
print(labyrinthe)


def afficher_labyrinthe(labyrinthe):
    # Affiche la représentation graphique du labyrinthe dans la console
    largeur, hauteur = len(labyrinthe), len(labyrinthe[0])

    for j in range(hauteur):
        # Boucle pour chaque ligne du labyrinthe

        for i in range(largeur):
            # Boucle pour chaque colonne du labyrinthe

            if labyrinthe[i][j][0]:
                # Si le mur nord est présent
                print("+---", end="")
                # Affiche un coin supérieur gauche du passage
            else:
                print("+   ", end="")
                # Affiche un passage sans mur au nord

        print("+")
        # Affiche le coin supérieur droit du passage pour terminer la ligne

        for i in range(largeur):
            # Nouvelle boucle pour chaque colonne

            if labyrinthe[i][j][3]:
                # Si le mur ouest est présent
                print("|   ", end="")
                # Affiche un mur vertical à gauche du passage
            else:
                print("    ", end="")
                # Affiche un passage sans mur à l'ouest

        print("|")
        # Affiche le mur vertical à droite du passage pour terminer la ligne

    for i in range(largeur):
        # Dernière boucle pour la dernière ligne du labyrinthe

        print("+---", end="")
        # Affiche le coin inférieur gauche du passage

    print("+")
    # Affiche le coin inférieur droit du passage pour terminer le labyrinthe

#2
def generer_labyrinthe_parfait(labyrinthe):
    # Génère un labyrinthe parfait en utilisant l'algorithme de parcours en profondeur modifié
    stack = []  # Pile pour suivre le parcours en profondeur
    visite = set()  # Ensemble pour stocker les cellules visitées
    x, y = 0, 0  # Coordonnées de départ

    def voisins_non_visites():
        # Fonction pour obtenir les voisins non visités de la cellule actuelle
        voisins = [(x + dx, y + dy) for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]]
        # Les déplacements possibles (Nord, Est, Sud, Ouest)
        return [(nx, ny) for nx, ny in voisins if 0 <= nx < largeur and 0 <= ny < hauteur and (nx, ny) not in visite]
        # Retourne les voisins non visités dans les limites du labyrinthe

    def supprimer_mur_entre(cellule1, cellule2):
        # Fonction pour supprimer le mur entre deux cellules
        dx = cellule2[0] - cellule1[0]
        dy = cellule2[1] - cellule1[1]
      # Calcul des différences entre les coordonnées des deux cellules
        if dx == 1:
            # Si la cellule2 est à droite de la cellule1
            labyrinthe[cellule1[0]][cellule1[1]][1] = False
            labyrinthe[cellule2[0]][cellule2[1]][3] = False
            # Suppression du mur droit de la cellule1 et du mur gauche de la cellule2
        elif dx == -1:
            # Si la cellule2 est à gauche de la cellule1
            labyrinthe[cellule1[0]][cellule1[1]][3] = False
            labyrinthe[cellule2[0]][cellule2[1]][1] = False
            # Suppression du mur gauche de la cellule1 et du mur droit de la cellule2
        elif dy == 1:
            # Si la cellule2 est en bas de la cellule1
            labyrinthe[cellule1[0]][cellule1[1]][2] = False
            labyrinthe[cellule2[0]][cellule2[1]][0] = False
            # Suppression du mur bas de la cellule1 et du mur haut de la cellule2
        elif dy == -1:
            # Si la cellule2 est en haut de la cellule1
            labyrinthe[cellule1[0]][cellule1[1]][0] = False
            labyrinthe[cellule2[0]][cellule2[1]][2] = False
            # Suppression du mur haut de la cellule1 et du mur bas de la cellule2
        # Modifie les murs entre les deux cellules pour créer un chemin

    stack.append((x, y))  # Ajoute la cellule de départ à la pile
    visite.add((x, y))  # Marque la cellule de départ comme visitée

    while stack:
        # Boucle principale du parcours en profondeur modifié (tant que n'est pas vide)

        voisins_non_visites_liste = voisins_non_visites()

        if voisins_non_visites_liste:
            # S'il y a des voisins non visités
            voisin = random.choice(voisins_non_visites_liste)
            # Choix d'un voisin au hasard
            supprimer_mur_entre((x, y), voisin)
            # Suppression du mur entre la cellule actuelle et le voisin choisi
            x, y = voisin
            stack.append((x, y))
            visite.add((x, y))
            # Ajout du voisin à la pile et marquage comme visité
        else:
            x, y = stack.pop()
            # S'il n'y a pas de voisins non visités, revenir en arrière dans le parcours




#3

def parcours_main_droite(labyrinthe):
    # Fonction pour effectuer un parcours du labyrinthe en suivant la méthode de la main droite
    largeur, hauteur = len(labyrinthe), len(labyrinthe[0])
    # Récupère les dimensions du labyrinthe

    x, y = 0, 0
    # Initialise les coordonnées de départ à (0, 0)

    direction = 0  # 0: Nord, 1: Est, 2: Sud, 3: Ouest
    # Initialise la direction de départ à Nord (0)

    chemin_md = [(x, y)]  # Liste pour stocker le chemin suivi

    while (x, y) != (largeur - 1, hauteur - 1):
        # Boucle principale jusqu'à atteindre la sortie du labyrinthe

        # Tourner à droite
        direction = (direction + 1) % 4
        # Incrémente la direction (Nord -> Est -> Sud -> Ouest) en tournant à droite

        dx, dy = [(0, -1), (1, 0), (0, 1), (-1, 0)][direction]
        # Obtient le déplacement (dx, dy) correspondant à la nouvelle direction

        # Vérifier si le mur à droite est ouvert
        if not labyrinthe[x][y][direction]:
            # Si le mur à droite est ouvert, déplace les coordonnées dans cette direction
            x, y = x + dx, y + dy
            chemin_md.append((x, y))  # Ajouter la cellule au chemin
        else:
            # Tourner à gauche s'il y a un mur à droite
            direction = (direction - 2) % 4
            # Change la direction en tournant à gauche (équivalent à tourner à droite deux fois)

            dx, dy = [(0, -1), (1, 0), (0, 1), (-1, 0)][direction]
            # Obtient le nouveau déplacement correspondant à la nouvelle direction

    return chemin_md







#4

def distance(labyrinthe):
    # Fonction pour calculer les distances dans le labyrinthe

    # Récupérer les dimensions du labyrinthe
    largeur, hauteur = len(labyrinthe), len(labyrinthe[0])

    # Initialiser une matrice D pour stocker les distances
    D = [[True] * hauteur for _ in range(largeur)]

    # Initialiser une file d'attente pour le parcours en largeur
    file_attente = deque()

    # Initialisation : la distance de la cellule (0,0) à elle-même est 0
    D[0][0] = 0

    # Ajouter la cellule d'origine (0,0) à la file d'attente
    file_attente.append((0, 0))

    # Parcours en largeur
    while file_attente:
        # Récupérer la première cellule de la file d'attente
        i, j = file_attente.popleft()

        # Recherche des cellules attenantes non encore traitées
        for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ni, nj = i + di, j + dj

            # Vérifie que la cellule voisine est à l'intérieur des limites du labyrinthe et qu'elle n'est pas bloquée par un mur au nord
            if 0 <= ni < largeur and 0 <= nj < hauteur and D[ni][nj] == True and not labyrinthe[ni][nj][0]:
                # Mettre la cellule dans la file d'attente et mettre à jour la distance
                D[ni][nj] = D[i][j] + 1
                file_attente.append((ni, nj))

    return D

def reconstituer_chemin(matrice_distances):
    # Récupérer les dimensions de la matrice
    largeur, hauteur = len(matrice_distances), len(matrice_distances[0])

    # Coordonnées de la sortie (cible)
    cible = (largeur - 1, hauteur - 1)

    # Vérifier que la sortie est atteignable
    if matrice_distances[cible[0]][cible[1]] == True:
        print("Pas de chemin solution.")
        return []

    # Initialiser la liste du chemin avec la cible
    chemin = [cible]

    # Parcourir la matrice des distances en partant de la cible
    while matrice_distances[cible[0]][cible[1]] != 0:
        # Recherche des cellules voisines avec une distance plus petite
        for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ni, nj = cible[0] - di, cible[1] - dj  # Utilisation de '-' ici

            # Vérifier que la cellule est dans les limites du labyrinthe
            if 0 <= ni < largeur and 0 <= nj < hauteur:
                # Vérifier si la distance diminue
                if matrice_distances[ni][nj] == matrice_distances[cible[0]][cible[1]] - 1:
                    # Ajouter la cellule au chemin
                    chemin.insert(0, (ni, nj))
                    cible = (ni, nj)
                    break

    return chemin







#affichage
largeur, hauteur = 5, 5
labyrinthe = initialiser_labyrinthe(largeur, hauteur)
generer_labyrinthe_parfait(labyrinthe)
afficher_labyrinthe(labyrinthe)

chemin_md = parcours_main_droite(labyrinthe)
print("Chemin avec la méthode de la main droite:", chemin_md)

d = distance(labyrinthe)
print("\nMatrice des distances :",d)

print("\nChemin solution:")
chemin_solution = reconstituer_chemin(d)
print(chemin_solution)
