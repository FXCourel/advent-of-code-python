import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.matriceBasique(": ")
convert_str_array_to_int(data)

dic = {e[0]: e[1] for e in data}
print(data)
print(dic)

while not type(dic["root"]) is int:
    for key, ins in dic.items():
        # print(key, ins)
        if type(ins) is str:
            op = ins[5]
            op1 = dic[ins[0:4]]
            op2 = dic[ins[7:11]]
            if type(op1) is int and type(op2) is int:
                dic[key] = int(eval("op1"+op+"op2"))
                # print(dic[key])

print(dic["root"])