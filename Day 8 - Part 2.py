import math

# Ouverture du fichier "puzzle input"
fichier = open('input.txt', 'r', encoding="utf-8")
instructions = fichier.readlines()

seed = instructions[0].split()[1].strip()
password_start = int(instructions[1].split()[2].strip())
password_length = int(instructions[2].split()[2].strip())

"""seed = "abcde"
password_start = 60
password_length = 8"""

# Partie 2 : on décale le début du mot de passe
password_start += 100000000000000

password = ""

# On cherche chaque lettre du mot de passe l'une après l'autre
for position in range(password_start, password_start + password_length):

    # Tant que la position est en dehors de la seed, on cherche d'où vient la lettre
    while position > len(seed):

        # Nombre de lettres ajoutées au-delà de la seed jusqu'à cette position
        reste = position - len(seed)

        # Étape N qui a créé cette lettre : plus petit N tel que N(N+1)/2 >= reste
        etape = (math.isqrt(8 * reste + 1) - 1) // 2
        if etape * (etape + 1) // 2 < reste:
            etape += 1

        # Longueur de la chaîne juste avant cette étape
        longueur_avant = len(seed) + (etape - 1) * etape // 2

        # La lettre est la k-ième lettre ajoutée pendant cette étape
        k = position - longueur_avant

        # Elle est la copie de la lettre située à la position 2N - k
        position = 2 * etape - k

    # La position est maintenant dans la seed (numérotée à partir de 1)
    password += seed[position - 1]

print(password)