import Graphes

# Ouverture du fichier "puzzle input"
fichier = open('input.txt', 'r', encoding="utf-8")
wires = fichier.readlines()

# Création du réseau de lampes
grid = Graphes.Graphe()
for wire in wires:
    wire = wire.strip().split("-")
    node = wire[0]
    neighbors = wire[1].split(",")
    grid.ajouter_noeud(node)
    for neighbor in neighbors:
        grid.ajouter_arete(node, neighbor)
        grid.ajouter_arete(neighbor, node)

# Recherche des quatre coins
corners = []
nodes = grid.liste_noeuds()
for node in nodes:
    neighbors = grid.voisins(node)
    if len(neighbors) == 2:
        corners.append(node)

# Recherche de deux coins situés sur un même côté
C0 = corners[0]
W = int(len(nodes)**0.5)
found = False
index = 1
while not found:
    C = corners[index]
    path = grid.dijkstra(C0,C)
    if grid.longueur_chemin(path) == W - 1:
        C1 = C
        found = True
    index += 1

# Calcul des distances de chaque lampe aux deux coins C0 et C1
d0 = grid.distances_depuis(C0)
d1 = grid.distances_depuis(C1)

# Calcul des coordonnées des lampes "1", "2", "3" par rapport au point C0
lamps = ["1", "2", "3"]
coords = [(47, 30), (29, 59), (56, 35)]
rel_coords = []
for lamp in lamps:
    X = (d0[lamp] - d1[lamp] + W - 1) // 2
    Y = d0[lamp] - X
    rel_coords.append((X, Y))

# Calcul des décalages entre les lampes "2" et "3" et la lampe "1"
X1, Y1 = rel_coords[0]
X2, Y2 = rel_coords[1]
X3, Y3 = rel_coords[2]
dX2 = X2 - X1
dY2 = Y2 - Y1
dX3 = X3 - X1
dY3 = Y3 - Y1

# Test des différentes "configurations" possibles (rotations et symétries miroir)
# Chaque configuration (8 au total) est codée par un entier sur 3 bits :
# Le premier bit est le signe de dX, le deuxième bit est le signe de dY, et le troisième bit gère l'échange dX <-> dY
found = False
config = 0
while not found and config < 8:
    code = bin(config)[2:]
    while len(code) != 3:
        code = "0" + code
    a = 1 if code[0] == "0" else -1
    b = 1 if code[1] == "0" else -1
    if code[2] == "0":
        sens = 1 # Sens direct (dX, dY)
        Xt2 = coords[0][0] + a * dX2
        Yt2 = coords[0][1] + b * dY2
        Xt3 = coords[0][0] + a * dX3
        Yt3 = coords[0][1] + b * dY3
        if Xt2 == coords[1][0] and Yt2 == coords[1][1] and Xt3 == coords[2][0] and Yt3 == coords[2][1]:
            found = True
    else:
        sens = -1 # Sens "inverse" (dY, dX)
        Xt2 = coords[0][0] + a * dY2
        Yt2 = coords[0][1] + b * dX2
        Xt3 = coords[0][0] + a * dY3
        Yt3 = coords[0][1] + b * dX3
        if Xt2 == coords[1][0] and Yt2 == coords[1][1] and Xt3 == coords[2][0] and Yt3 == coords[2][1]:
            found = True
    config += 1

# Détermination des coordonnées de la lampe "2026"
X = (d0["2026"] - d1["2026"] + W - 1) // 2
Y = d0["2026"] - X
dX = X - X1
dY = Y - Y1
if sens == 1:
    Xf = coords[0][0] + a * dX
    Yf = coords[0][1] + b * dY
else:
    Xf = coords[0][0] + a * dY
    Yf = coords[0][1] + b * dX
print(Xf, Yf)
