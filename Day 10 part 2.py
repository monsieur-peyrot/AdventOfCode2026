import heapq

file = open("input.txt", "r")
texte = file.read().strip()
regions = texte.split("\n\n")   # les régions sont séparées par une ligne vide

def distances_vers_abris(grille, abris):
    # Parcours en largeur parti de tous les abris à la fois :
    # distance de chaque case à l'abri le plus proche
    dist = {}
    a_traiter = []
    for abri in abris:
        dist[abri] = 0
        a_traiter.append(abri)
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

def deplacer(grille, etat, dl, dc):
    # Déplace tous les robots d'un cran dans la direction (dl, dc) s'ils le peuvent
    # L'état est trié : en allant vers le haut ou la gauche, on traite l'ordre normal,
    # vers le bas ou la droite, l'ordre inverse (les plus avancés d'abord)
    if dl + dc < 0:
        ordre = list(etat)
    else:
        ordre = list(reversed(etat))

    occupees = set(etat)
    nouvelles_positions = []

    for ligne, colonne in ordre:
        nl = ligne + dl
        nc = colonne + dc
        if grille[nl][nc] != "#" and (nl, nc) not in occupees:
            occupees.remove((ligne, colonne))
            occupees.add((nl, nc))
            nouvelles_positions.append((nl, nc))
        else:
            nouvelles_positions.append((ligne, colonne))

    return tuple(sorted(nouvelles_positions))   # on retrie pour garder un état unique

def tous_dans_un_abri(grille, etat):
    for ligne, colonne in etat:
        if grille[ligne][colonne] != "S":
            return False
    return True

def estimation(vers_abri, etat):
    # Le robot le plus loin d'un abri impose un minimum d'instructions
    pire = 0
    for position in etat:
        if position not in vers_abri:
            return 10**9    # un robot ne peut jamais atteindre un abri
        if vers_abri[position] > pire:
            pire = vers_abri[position]
    return pire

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

    vers_abri = distances_vers_abris(grille, abris)

    depart = tuple(sorted(robots))

    # A* : la file contient (coût estimé total, instructions déjà envoyées, état)
    dist = {depart: 0}
    file_priorite = [(estimation(vers_abri, depart), 0, depart)]
    minimum = -1

    while len(file_priorite) > 0:
        estime, g, etat = heapq.heappop(file_priorite)

        if g > dist[etat]:
            continue    # on a déjà trouvé mieux pour cet état

        if tous_dans_un_abri(grille, etat):
            minimum = g
            break

        for dl, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nouvel_etat = deplacer(grille, etat, dl, dc)
            if nouvel_etat == etat:
                continue    # aucun robot n'a bougé
            if nouvel_etat not in dist or g + 1 < dist[nouvel_etat]:
                dist[nouvel_etat] = g + 1
                heapq.heappush(file_priorite, (g + 1 + estimation(vers_abri, nouvel_etat), g + 1, nouvel_etat))

    print(minimum)
    produit *= minimum

print(produit)