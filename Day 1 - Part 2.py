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
    min = 1E15
    ID_min = 0
    for item in items:
        if items[item] < min:
            min = items[item]
            ID_min = item
    items.pop(ID_min)
    result *= ID_min
print(result)
        
    