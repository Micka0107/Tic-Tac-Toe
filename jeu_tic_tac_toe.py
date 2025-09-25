taille = 9
case = []
for i in range (taille):
    case.append(" ")

def grille():
    print("-------------")
    for i in range(3):
        print(f"| {case[i*3]} | {case[i*3+1]} | {case[i*3+2]} |")
        if i <= 2:
            print("-------------")

def aligner():
    ligne = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8),
             (0, 4, 8), (2, 4, 6)]
    for j in ligne:
        if case[j[0]] == case[j[1]] == case[j[2]] != ' ':
            return case[j[0]]
    return False

joueur = 'X'
coup = 0
while coup < taille:
    grille()
    mouvement_valide = False
    while not mouvement_valide:
        positions = int(input(f"Joueur {joueur}, entrez votre coup (1-9) : "))
        if case[(positions) - 1] == ' ':
            case[(positions) - 1] = joueur
            mouvement_valide = True
        else:
            print("Case déjà occupé, réessayez !")
    resultat = aligner()
    if resultat:
        grille()
        print(f"Joueur {resultat} gagne !")
        break
    joueur = 'O' if joueur == 'X' else 'X'
    coup += 1
if coup == taille:
    grille()
    print("Match nul !")