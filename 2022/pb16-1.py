import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(' ')

dic = {}
for e in data:
    dic[e[1]] = {
        "flow": e[4][5:-1],
        "caves": e[9::],
        "opened": False,
        "openTurn": -1
        # "etapePrecedente": 
    }

def pressure(dic, tour):
    n = 0
    for t in dic:
        if t["opened"]:
            n+= t["floc"]*(tour-t["openTurn"])
    return n

convert_str_dic_to_int(dic)

print(dic)
pressure = 0
tour_max = 30

etape_precedente = {k: -1 for k in dic.keys()}
etape_courante = {k: -1 for k in dic.keys()}
etape_precedente["AA"] = 0
possibilities = []

for tour in range(tour_max):

    for cave in etape_precedente:

        if etape_precedente["cave"] == -1:
            continue

        if not dic[cave]["opened"] and dic[cave]["flow"]:

            etape_precedente[]

        for next_cave, :

            if ["flow"]     