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
        if button[1] == "*":
            number = int(button[2]) * number
        elif button[1] == "/":
            number = number // int(button[2])
        elif button == "[bksp]":
            number = number // 10
        elif button[2] == "-":
            number = int(str(number).replace(button[1], button[4]))
        elif button[0] == "[" and button[2] == "]":
            number = 10 * number + int(button[1])
        elif button == "[oct]":
            number = int(oct(number)[2:])
    numbers.add(number)
print(sum(numbers))
