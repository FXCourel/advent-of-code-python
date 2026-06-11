import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

Monkeys = []
data = getInput.matriceSeparesEspaces(' ')
convert_str_array_to_int(data)
print(data)
ppcm = 1
for monk in data:
    print(monk)
    Monkeys.append({
        "items": monk[1][2::],
        "operation": monk[2][4::],
        "test": monk[3][3],
        "true": monk[4][5],
        "false": monk[5][5],
        "score": 0
    })
    ppcm *= monk[3][3]

print(data) 
print()
print(Monkeys)
print()


for i in range(10000):

    print(i)

    for monk in Monkeys:

        for item in monk["items"]:

            worry = item
            if monk["operation"][0] == "+":
                if monk["operation"][1] == "old":
                    worry *= 2
                else:
                    worry += monk["operation"][1]
            if monk["operation"][0] == "*":
                if monk["operation"][1] == "old":
                    worry *= worry
                else:
                    worry *= monk["operation"][1]
            worry %= ppcm
            if worry % monk["test"] == 0:

                Monkeys[monk["true"]]["items"].append(worry)

            else:

                Monkeys[monk["false"]]["items"].append(worry)


            monk["score"] += 1

        monk["items"] = []

for monk in Monkeys:
    print(monk)