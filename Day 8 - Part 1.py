# Ouverture du fichier "puzzle input"
fichier = open('input.txt', 'r', encoding="utf-8")
instructions = fichier.readlines()

seed = instructions[0].split()[1].strip()
password_start = int(instructions[1].split()[2].strip())
password_length = int(instructions[2].split()[2].strip())

"""seed = "abcde"
password_start = 60
password_length = 8"""

long_string = seed
index = 1

while len(long_string) <= password_start + password_length:
    chars = long_string[index - 1:index + index - 1]
    long_string += chars[::-1]
    #print(long_string)
    index += 1
    
print(long_string[password_start - 1:password_start + password_length - 1])