fichier = open('input.txt', 'r', encoding="utf-8")
programme = fichier.read().strip()

colors = "roygbv" * 1000
index = 0
PC = 0

nouveau_programme = ""
for instruction in "rvbgyo":
    nouveau_programme = nouveau_programme + instruction * programme.count(instruction)
programme = nouveau_programme

while PC < len(programme):
    instruction = programme[PC]
    index += 1
    while instruction != colors[index]:
        index += 1
    PC += 1

print(index)