fichier = open('input.txt', 'r', encoding="utf-8")
lines = fichier.readlines()

#lines = ["#####"] * 5
#lines = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]

N = len(lines)

compteur = 0

for y in range(0, N-1):
    for x in range(0, N-1):
        if lines[y][x] == "#":
            for taille in range(1, N - max(x, y)):
                if lines[y+taille][x] == "#" and lines[y][x+taille] == "#" and lines[y+taille][x+taille] == "#":
                    compteur += 1
                    #print(compteur)
                    
print(compteur)