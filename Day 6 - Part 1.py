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

# Recherche du noeud qui est à égale distance de chaque coin
found = False
index = 0
while not found and index < len(nodes):
    distances = []
    node = nodes[index]
    for corner in corners:
        path = grid.dijkstra(node, corner)
        distances.append(grid.longueur_chemin(path))
    if distances[0] == distances[1] == distances[2] == distances[3]:
        found = True
    else:
        index += 1
    
print(nodes[index])