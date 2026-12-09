fichier = open('input.txt', 'r', encoding="utf-8")
lines = fichier.readlines()

#lines = ["#######"] * 7
#lines = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]

N = len(lines)

compteur = 0

for y1 in range(0, N):
    for x1 in range(0, N):
        if lines[y1][x1] == "#":
            for y2 in range(0, N):
                for x2 in range(0, N):
                    if not(x1 == x2 and y1 == y2):
                        if lines[y2][x2] == "#":
                            a = x2-x1
                            b = y2-y1
                            x3 = x2 - b
                            y3 = y2 + a
                            x4 = x1 - b
                            y4 = y1 + a
                            if x3 >= 0 and x3 < N:
                                if y3 >= 0 and y3 < N:
                                    if x4 >= 0 and x4 < N:
                                        if y4 >= 0 and y4 < N:
                                            if lines[y3][x3] == "#" and lines[y4][x4] == "#":
                                                compteur += 1
                                                #print(compteur//4)

print(compteur // 4)