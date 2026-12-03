fichier = open('input.txt', 'r', encoding="utf-8")
lines = fichier.readlines()
items = {}
for line in lines:
    ID = int(line)
    if ID not in items:
        items[ID] = 1
    else:
        items[ID] += 1
result = 1
for i in range(3):
    max = 0
    ID_max = 0
    for item in items:
        if items[item] > max:
            max = items[item]
            ID_max = item
    items.pop(ID_max)
    result *= ID_max
print(result)
        
    