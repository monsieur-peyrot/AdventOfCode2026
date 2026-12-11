file = open("input.txt", "r")
texte = file.read().strip()
regions = texte.split("\n\n")   # les régions sont séparées par une ligne vide

INFINI = 10**9

def distances(grille, depart):
    # Parcours en largeur : distance minimale du départ à chaque case accessible
    dist = {depart: 0}
    a_traiter = [depart]
    debut = 0
    while debut < len(a_traiter):
        ligne, colonne = a_traiter[debut]
        debut += 1
        for dl, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nl = ligne + dl
            nc = colonne + dc
            if grille[nl][nc] != "#" and (nl, nc) not in dist:
                dist[(nl, nc)] = dist[(ligne, colonne)] + 1
                a_traiter.append((nl, nc))
    return dist

def assigner(i, utilises, cout, memo):
    # Coût minimal pour placer les robots i, i+1, ... sachant que les abris "utilises" sont pris
    if i == len(cout):
        return 0
    cle = (i, utilises)
    if cle in memo:
        return memo[cle]
    meilleur = INFINI
    for j in range(len(cout[i])):
        if j not in utilises:
            total = cout[i][j] + assigner(i + 1, utilises | {j}, cout, memo)
            if total < meilleur:
                meilleur = total
    memo[cle] = meilleur
    return meilleur

produit = 1

for region in regions:

    grille = []
    for ligne in region.split("\n"):
        grille.append(ligne.strip())

    # Repérage des robots et des abris
    robots = []
    abris = []
    for l in range(len(grille)):
        for c in range(len(grille[l])):
            if grille[l][c] == "@":
                robots.append((l, c))
            elif grille[l][c] == "S":
                abris.append((l, c))

    # cout[i][j] = nombre d'instructions pour amener le robot i dans l'abri j
    cout = []
    for robot in robots:
        dist = distances(grille, robot)
        ligne_cout = []
        for abri in abris:
            if abri in dist:
                ligne_cout.append(dist[abri])
            else:
                ligne_cout.append(INFINI)   # abri inaccessible pour ce robot
        cout.append(ligne_cout)

    minimum = assigner(0, frozenset(), cout, {})
    print(minimum)
    produit *= minimum

print(produit)