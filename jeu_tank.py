import random
import time  # Pour faire une pause entre chaque déplacement de la balle

# Constantes
point = "."
thunk = "T"
x, y = 2, 2
up = "Z"
down = "S"
left = "Q"
right = "D"
fire = "F"

# Générer des murs aléatoires
murs = []
while len(murs) < 3:
    a, b = random.randint(0, 4), random.randint(0, 4)
    if (a, b) not in murs and (a, b) != (x, y):
        murs.append((a, b))

# Fonction pour afficher la grille
def afficher_grille(tir=None, explosion=None):
    print("\n" * 5)
    for i in range(5):
        for j in range(5):
            if i == x and j == y:
                print(thunk, end="   ")
            elif (i, j) in murs:
                print("🎯", end="  ")
            elif explosion is not None and (i, j) == explosion:
                print("X", end="   ")
            elif tir is not None and (i, j) == tir:
                print("*", end="   ")
            else:
                print(".", end="   ")
        print("\n")

# Dernière direction
last_direction = down

# Boucle du jeu
while True:
    afficher_grille()
    cmd = input("Commande (Z/S/Q/D pour bouger, F pour tirer): ").upper()
    
    nx, ny = x, y
    if cmd in [up, down, left, right]:
        last_direction = cmd
        if cmd == up:
            nx -= 1
        elif cmd == down:
            nx += 1
        elif cmd == left:
            ny -= 1
        elif cmd == right:
            ny += 1

        if 0 <= nx < 5 and 0 <= ny < 5 and (nx, ny) not in murs:
            x, y = nx, ny

    elif cmd == fire:
        # Coordonnées de départ du tir
        px, py = x, y
        dx, dy = 0, 0

        if last_direction == up:
            dx = -1
        elif last_direction == down:
            dx = 1
        elif last_direction == left:
            dy = -1
        elif last_direction == right:
            dy = 1

        # Lancer le projectile
        while True:
            px += dx
            py += dy
            if px < 0 or px >= 5 or py < 0 or py >= 5:
                # Bord atteint → explosion
                afficher_grille(explosion=(px - dx, py - dy))
                time.sleep(0.5)
                break
            elif (px, py) in murs:
                # Mur touché → explosion
                murs.remove((px, py))
                afficher_grille(explosion=(px, py))
                time.sleep(0.5)
                break
            else:
                afficher_grille(tir=(px, py))
                time.sleep(0.2)  # Animation balle

