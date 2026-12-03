from const import *
from random import random

# Type plateau qui est une liste de bloc, un bloc étant représenté par une
type plateau_t = list[list[float]]

alpha: float = K / (5*K + KL)

# Retourne l'ensemble des coordonnées du plateau dont le seuil de force est dépassé
def coordonnes_seuil_depasse(plateau: plateau_t) -> list[tuple[int,int]]:
    res: list[tuple[int,int]] = []

    for x in range(LONGUEURE_PLATEAU):
        for y in range(LONGUEURE_PLATEAU):
            if(plateau[x][y] >= F_RUPTURE):
                res.append((x,y))
    return res

def coordonnes_seuil_maximum(plateau: plateau_t) -> tuple[int,int]:
    """Renvoie les coordonées du seuil maximum dans le plateau.

    Prend en paramètre un plateau de type plateau_t
    et renvoie un tuple de deux entiers (x, y)
    correspondant aux coordonnées du seuil maximum.
    """
    if not plateau or not plateau[0]:
        raise ValueError("Le plateau est vide : impossible de trouver le seuil maximum.")

    indice_max: tuple[int,int] = 0,0
    valeur_max: float = plateau[0][0]

    for x in range(LONGUEURE_PLATEAU):
        for y in range(LONGUEURE_PLATEAU):
            if(plateau[x][y] > valeur_max):
                indice_max = x,y
                valeur_max = plateau[x][y]
    return indice_max

def valeur_seuil_max(plateau: plateau_t) -> float:
    """Renvoie la valeur du seuil maximum dans le plateau.

    Prend en paramètre un plateau de type plateau_t
    et renvoie le flottant correspond à la valeur du seuil max dans le plateau.
    """
    x: int
    y: int
    x,y = coordonnes_seuil_maximum(plateau)
    return plateau[x][y]

def perturbation_globale(plateau: plateau_t) -> plateau_t:
    """Réalise la perturbation globale :
    récupère la valeur du seuil le plus haute du plateau
    et ajoute à chaque élément la difference entre le seuil et la valeur la plus haute.

    Prend en paramètre un plateau de type plateau_t
    et renvoie le plateau mis à jour après la perturbation globale.
    """
    f_max: float = valeur_seuil_max(plateau)
    # Supposition que l'on a pas besoin de la valeur absolue de la difference, car pas indiqué dans le papier
    difference: float = F_RUPTURE - f_max

    for x in range(LONGUEURE_PLATEAU):
            for y in range(LONGUEURE_PLATEAU):
                plateau[x][y] += difference

    return plateau

def rupture(plateau: plateau_t, x: int ,y: int):
    """Réalise la rupture:
    Transfère une partie de la force se trouvant aux coordonnées (x,y) à ses voisins
    """
    forces_alentours: list[tuple[int,int,float]] = []

    if x != 0:
        forces_alentours.append((x-1, y, plateau[x-1][y]))
    if x != LONGUEURE_PLATEAU - 1:
        forces_alentours.append((x+1, y, plateau[x+1][y]))
    if y != 0:
        forces_alentours.append((x, y-1, plateau[x][y-1]))
    if y != LONGUEURE_PLATEAU - 1:
        forces_alentours.append((x, y+1, plateau[x][y+1]))

    forces_alentours.sort(key=lambda f: f[2], reverse=True)
    max_alentours = forces_alentours[0]

    coef: float = alpha
    if(plateau[x][y] != 0):
        coef = (F_RUPTURE - max_alentours[2]) / plateau[x][y]
        coef = coef if coef <= alpha else alpha
    
    # force qui sera ajoutée aux voisins
    force_ajoutee: float = coef * plateau[x][y]
    # on met la force actuelle à 0
    plateau[x][y] = 0

    # on répartie la force sur ses voisins
    for adjacent in forces_alentours:
        plateau[adjacent[0]][adjacent[1]] += force_ajoutee

    

# Génère le plateau avec des forces aléatoires
plateau: plateau_t = [[random() * F_RUPTURE for _ in range(LONGUEURE_PLATEAU)] for _ in range(LONGUEURE_PLATEAU)]