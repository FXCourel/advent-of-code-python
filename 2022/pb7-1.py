import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
def somme(tab):
    s = 0
    for e in tab:
        if type(e) is int:
             s += e
        if type(e) is list:
            s += e[0]
    return s

data = getInput.matrice_basique(' ')
# print(data)
dossiers = ["/"]
pos = [dossiers]

mini = 10000000000000000
wanted = 30000000-(70000000-44376732)
i = 0
emplacement = dossiers
while data[i] != ["EOF"]:
    # print(data[i])
    # print("POSMAIN", pos)
    # print("DOSSIERS", dossiers)
    if data[i][1] == "cd":
        if data[i][2] == "..": #cd out
            # print("--------------")
            # print("POS", pos, emplacement)
            pos.pop()
            # print("CDOUT", emplacement, dossiers, pos)
            emplacement[0] = somme(emplacement)
            print(emplacement[0])
            if emplacement[0] >= wanted and emplacement[0] < mini:
                print("MINI CHANGED")
                mini = emplacement[0]
            emplacement = pos[-1]
            # j = 0
            # # print("POS",pos)
            # while emplacement[0] != pos[-1]:
            #     print("EMP",emplacement, pos[-1], pos[j])
            #     for e in emplacement:
            #         if type(e) is list:
            #             try:
            #                 if e[0] == pos[j]:
            #                     print("TROUVE", e[0])
            #                     emplacement = e
            #             except:
            #                 print(e, pos, j)
            #                 exit()
                # j += 1
            # print("FIN")
        else: #cd in
            for e in emplacement:
                # print(e, emplacement)
                if type(e) is list and e[0] == data[i][2]:
                    emplacement = e
                    break
            pos.append(e)
    elif data[i][1] == "ls":
        pass
    elif data[i][0] == "dir":
        emplacement.append([data[i][1]])
    else:
        emplacement.append(int(data[i][0]))
    i += 1
while pos!=[dossiers]:
    # print("--------------")
    # print("POS", pos, emplacement)
    pos.pop()
    # print("CDOUT", emplacement, dossiers, pos)
    emplacement[0] = somme(emplacement)
    if emplacement[0] >= wanted and emplacement[0] < mini:
        mini = emplacement[0]
    emplacement = pos[-1]
dossiers[0] = somme(dossiers)
print(dossiers)
print(mini)