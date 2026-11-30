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
    x: int
    y: int
    x,y = coordonnes_seuil_maximum(plateau)
    return plateau[x][y]

# Génère le plateau avec des forces aléatoires
plateau: plateau_t = [[random() * F_RUPTURE for _ in range(LONGUEURE_PLATEAU)] for _ in range(LONGUEURE_PLATEAU)]
