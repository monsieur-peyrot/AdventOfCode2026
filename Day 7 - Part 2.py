from fractions import Fraction  # Pour calculer avec des fractions exactes (pas d'arrondi)

# Ouverture du fichier "puzzle input"
fichier = open('input.txt', 'r', encoding="utf-8")
instructions = fichier.readlines()

cible = "X"  # Partie 2 : on cherche l'emplacement de "X"

found = False
bloque = False
positions = {}
PC = 0
progres = False  # A-t-on résolu au moins une instruction pendant ce tour de liste ?

# ================= PHASE 1 : algorithme de la partie 1 =================
while not found and not bloque:
    instruction = instructions[PC].strip().split()
    
    if len(instruction) == 4: # Cas "X is at x,y"
        thing = instruction[0]
        coords = instruction[3].split(",")
        positions[thing] = (int(coords[0]), int(coords[1]))
        instructions.pop(PC)
        PC -= 1
        progres = True
        
    elif len(instruction) == 5: # Cas "X is ±x,±y from Y"
        if instruction[4] in positions: # Est-ce qu'on a déjà trouvé Y ?
            thing = instruction[0]
            ref = instruction[4]
            offsets = instruction[2].split(",")
            positions[thing] = (positions[ref][0] + int(offsets[0]), positions[ref][1] + int(offsets[1]))
            instructions.pop(PC)
            PC -= 1
            progres = True
    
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
            progres = True
    
    PC += 1
    if PC >= len(instructions):
        PC = 0
        if not progres: # Un tour complet sans rien résoudre : la phase 1 est bloquée
            bloque = True
        progres = False
    
    if cible in positions: # Est-ce qu'on a trouvé la cible ?
        found = True

# ================= PHASE 2 : on résout les équations restantes =================
def remplacer(expr, v, definition):
    # Dans expr, remplace l'inconnue v (présente dans expr) par sa définition
    k = expr.pop(v)
    for cle in definition:
        expr[cle] = expr.get(cle, 0) + k * definition[cle]
        if expr[cle] == 0:
            del expr[cle]

if not found:
    print("Phase 1 bloquée,", len(instructions), "instructions restantes : passage aux équations")
    # Une expression est un dictionnaire : {lieu: coefficient, ..., "cx": constante x, "cy": constante y}
    # Une équation signifie : expression = 0
    definitions = {} # lieu -> expression qui le définit (en fonction d'autres lieux encore inconnus)
    contradictions = 0
    
    for ligne in instructions:
        instruction = ligne.strip().split()
        thing = instruction[0]
        
        if len(instruction) == 5: # "T is dx,dy from R"  devient  T - R - (dx,dy) = 0
            offsets = instruction[2].split(",")
            equation = {thing: Fraction(1)}
            equation[instruction[4]] = Fraction(-1)
            equation["cx"] = Fraction(-int(offsets[0]))
            equation["cy"] = Fraction(-int(offsets[1]))
        else: # "T is between Y and Z"  devient  2T - Y - Z = 0
            equation = {thing: Fraction(2)}
            equation[instruction[3]] = Fraction(-1)
            equation[instruction[5]] = Fraction(-1)
        
        # 1) Les lieux déjà connus sont remplacés par leurs coordonnées
        for nom in list(equation):
            if nom.isupper() and nom in positions: # (isupper : les noms de lieux sont en majuscules, pas "cx"/"cy")
                k = equation.pop(nom)
                equation["cx"] = equation.get("cx", 0) + k * positions[nom][0]
                equation["cy"] = equation.get("cy", 0) + k * positions[nom][1]
        
        # 2) Les inconnues déjà éliminées sont remplacées par leur définition
        for nom in list(equation):
            if nom in definitions and nom in equation:
                remplacer(equation, nom, definitions[nom])
        
        # 3) Que reste-t-il comme inconnues dans l'équation ?
        inconnues = [nom for nom in equation if nom.isupper()]
        
        if len(inconnues) == 0: # Plus d'inconnue : l'équation doit être vraie (0 = 0)
            if equation.get("cx", 0) != 0 or equation.get("cy", 0) != 0:
                contradictions += 1
        else: # On isole la première inconnue v : v = (le reste de l'équation)
            v = inconnues[0]
            k = equation.pop(v)
            nouvelle = {}
            for cle in equation:
                nouvelle[cle] = -equation[cle] / k
            for w in definitions: # Les anciennes définitions qui utilisaient v sont mises à jour
                if v in definitions[w]:
                    remplacer(definitions[w], v, nouvelle)
            definitions[v] = nouvelle
    
    if contradictions > 0:
        print("Attention :", contradictions, "équations contradictoires")
    
    if cible not in definitions:
        print(cible, "n'est pas déterminé")
    else:
        reste = [nom for nom in definitions[cible] if nom.isupper()]
        if len(reste) > 0:
            print(cible, "dépend encore de :", reste)
        else:
            x = definitions[cible].get("cx", 0)
            y = definitions[cible].get("cy", 0)
            if x.denominator != 1 or y.denominator != 1:
                print("Coordonnées non entières :", x, y)
            positions[cible] = (int(x), int(y))
            found = True

if found:
    print(positions[cible])
