fichier = open('input.txt', 'r', encoding="utf-8")
barcodes = fichier.readlines()

giantbarcode = ""
for barcode in barcodes:
    giantbarcode += barcode.strip()

#giantbarcode = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

found = False
ni = 0
while not found and ni < len(giantbarcode):
    ni += 1
    tableau = ["?"] * ni
    good = True
    for i in range(len(giantbarcode)):
        index = i % ni
        if tableau[index] == "?":
            tableau[index] = giantbarcode[i]
        elif tableau[index] != giantbarcode[i] and giantbarcode[i] != "?":
            good = False
    if good:
        found = True
    
print(ni)
        