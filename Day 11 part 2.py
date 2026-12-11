file = open("input.txt", "r")
programme = file.readlines()

INFINI = 10**30   # "assez grand" pour représenter l'infini

def fusionner(intervalles):
    # Trie les intervalles et fusionne ceux qui se touchent ou se chevauchent
    intervalles.sort()
    resultat = []
    for debut, fin in intervalles:
        if resultat and debut <= resultat[-1][1] + 1:
            if fin > resultat[-1][1]:
                resultat[-1] = (resultat[-1][0], fin)
        else:
            resultat.append((debut, fin))
    return resultat

def couper(intervalles, mini, maxi):
    # Ne garde que la partie des intervalles comprise entre mini et maxi
    resultat = []
    for debut, fin in intervalles:
        debut = max(debut, mini)
        fin = min(fin, maxi)
        if debut <= fin:
            resultat.append((debut, fin))
    return resultat

# Ensemble des valeurs de acc qui nous intéressent : au départ, seulement 2026
cibles = [(2026, 2026)]

# On remonte le programme, de la dernière ligne à la première
for ligne in reversed(programme):

    instruction = ligne.strip().split()
    if len(instruction) == 0:   # ligne vide éventuelle
        continue

    first = instruction[2]
    second = instruction[4]
    operation = instruction[3]

    # Valeurs de acc AVANT l'instruction qui donnent une valeur cible APRÈS
    antecedents = []
    if operation == "+":                 # acc = acc + X   -->   avant = apres - X
        X = int(second)
        for debut, fin in cibles:
            antecedents.append((debut - X, fin - X))
    else:                                # acc = X - acc   -->   avant = X - apres
        X = int(first)
        for debut, fin in cibles:
            antecedents.append((X - fin, X - debut))

    if "if" not in instruction: # Gestion des instructions simples

        cibles = fusionner(antecedents)

    else: # Gestion des tests

        condition = instruction[7]
        threshold = int(instruction[8])

        if condition == "<":
            # instruction exécutée si acc < threshold
            zone_test = (-INFINI, threshold - 1)
            zone_reste = (threshold, INFINI)
        else:
            # instruction exécutée si acc > threshold
            zone_test = (threshold + 1, INFINI)
            zone_reste = (-INFINI, threshold)

        # Cas 1 : condition vraie, l'instruction a été exécutée
        cas_execute = couper(antecedents, zone_test[0], zone_test[1])
        # Cas 2 : condition fausse, rien n'a changé, acc était déjà une cible
        cas_ignore = couper(cibles, zone_reste[0], zone_reste[1])

        cibles = fusionner(cas_execute + cas_ignore)

# On compte tous les entiers contenus dans les intervalles restants
total = 0
for debut, fin in cibles:
    total += fin - debut + 1

print(total)