import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(": ")
convert_str_array_to_int(data)

dic = {e[0]: e[1] for e in data}
dic["root"] = dic["root"].replace("+", "=")
print(data)
print(dic)
init = dic.copy()

keys = []
while len(keys) != len(dic):
    for e, v in dic.items():
        if not e in keys:
            # print(e, v, keys)
            if type(v) is int:
                keys.append(e)
            else:
                op1 = v[0:4]
                op2 = v[7:11]
                # print(op1, op2)
                if op1 in keys and op2 in keys:
                    keys.append(e)

# print(keys)
print("SORTED")


n = 0
while True:
    dic["humn"] = n
    if not n%1000:
        print(n)
    while not type(dic["root"]) is bool:
        for key in keys:
            ins = dic[key]
            # print(key, ins)
            if type(ins) is str:
                op = ins[5]
                op1 = dic[ins[0:4]]
                op2 = dic[ins[7:11]]
                if type(op1) is int and type(op2) is int:
                    dic[key] = int(eval("op1"+op+"op2")) if op != "=" else bool(eval("op1 == op2"))
                    # print(dic[key])
    if dic["root"]:
        print(n)
        break
    dic = init.copy()
    n += 1

print(dic["root"])