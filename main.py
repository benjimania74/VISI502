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

# Génère le plateau avec des forces aléatoires
plateau: plateau_t = [[random() * F_RUPTURE for _ in range(LONGUEURE_PLATEAU)] for _ in range(LONGUEURE_PLATEAU)]
