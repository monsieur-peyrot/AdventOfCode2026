file = open("input.txt", "r")
programme = file.readlines()

PC = 0
acc = 2026

while PC < len(programme):

    instruction = programme[PC].strip().split()
    print(PC, instruction)
    first = instruction[2]
    second = instruction[4]
    operation = instruction[3]

    if "if" not in instruction: # Gestion des instructions simples

        if operation == "+":
            acc = eval(first) + eval(second)
        else:
            acc = eval(first) - eval(second)

    else: # Gestion des tests

        condition = instruction[7]
        threshold = instruction[8]

        if condition == "<":

            if acc < eval(threshold):
                if operation == "+":
                    acc = eval(first) + eval(second)
                else:
                    acc = eval(first) - eval(second)

        else:

            if acc > eval(threshold):
                if operation == "+":
                    acc = eval(first) + eval(second)
                else:
                    acc = eval(first) - eval(second)

    PC += 1

print(acc)



