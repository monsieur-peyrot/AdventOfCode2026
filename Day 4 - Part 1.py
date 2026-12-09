fichier = open('input.txt', 'r', encoding="utf-8")
barcodes = fichier.readlines()

#barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

number = 0

for barcode in barcodes:
    barcode = barcode.strip()
    found = False
    ni = 0
    while not found and ni < len(barcode):
        ni += 1
        tableau = ["?"] * ni
        good = True
        for i in range(len(barcode)):
            index = i % ni
            if tableau[index] == "?":
                tableau[index] = barcode[i]
            elif tableau[index] != barcode[i] and barcode[i] != "?":
                good = False
        if good:
            found = True
    number += ni
    
print(number)
        