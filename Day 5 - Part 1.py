fichier = open('input.txt', 'r', encoding="utf-8")
buttons = fichier.read().split()
buttons = ["    "] + buttons

numbers = set()

for i in range(1000):
    number = 0
    sequence = str(i)
    while len(sequence) < 3:
        sequence = "0" + sequence
    for j in range(3):
        button = buttons[int(sequence[j])]
        if button == "[*5]":
            number = 5 * number
        elif button == "[*6]":
            number = 6 * number
        elif button == "[1]":
            number = 10 * number + 1
        elif button == "[7]":
            number = 10 * number + 7
        elif button == "[bksp]":
            number = number // 10
        elif button == "[0->8]":
            number = int(str(number).replace("0", "8"))
        elif button == "[1->9]":
            number = int(str(number).replace("1", "9"))
        elif button == "[oct]":
            number = int(oct(number)[2:])
        elif button == "[/3]":
            number = number // 3
    numbers.add(number)
print(sum(numbers))
