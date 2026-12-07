# Ouverture du fichier "puzzle input"
fichier = open('input.txt', 'r', encoding="utf-8")
instructions = fichier.readlines()

found = False
positions = {}
PC = 0

while not found:
    instruction = instructions[PC].strip().split()
    
    if len(instruction) == 4: # Cas "X is at x,y"
        thing = instruction[0]
        coords = instruction[3].split(",")
        positions[thing] = (int(coords[0]), int(coords[1]))
        instructions.pop(PC)
        PC -= 1
        
    elif len(instruction) == 5: # Cas "X is ±x,±y from Y"
        if instruction[4] in positions: # Est-ce qu'on a déjà trouvé Y ?
            thing = instruction[0]
            ref = instruction[4]
            offsets = instruction[2].split(",")
            positions[thing] = (positions[ref][0] + int(offsets[0]), positions[ref][1] + int(offsets[1]))
            instructions.pop(PC)
            PC -= 1
    
    else: # Dernier cas : "X is between Y and Z"
        if instruction[3] in positions and instruction[5] in positions: # Est-ce qu'on a déjà trouvé Y et Z ?
            thing = instruction[0]
            Y = instruction[3]
            Z = instruction[5]
            Xm = (positions[Y][0] + positions[Z][0]) // 2
            Ym = (positions[Y][1] + positions[Z][1]) // 2
            positions[thing] = (Xm, Ym)
            instructions.pop(PC)
            PC -= 1
    
    PC += 1
    if PC >= len(instructions):
        PC = 0
    
    if "SHOVEL" in positions:
        found = True
        
print(positions["SHOVEL"])
            
            