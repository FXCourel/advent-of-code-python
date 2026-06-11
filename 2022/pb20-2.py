import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *

data = getInput.colonneBasique()
convert_str_array_to_int(data)
print(data)

for i in range(len(data)):
    data[i] = (data[i]*811589153, i)

def move(tab, index, n):
    for i in range(index, index+n):
        tab[i%len(tab)], tab[(i+1)%len(tab)] = tab[(i+1)%len(tab)], tab[i%len(tab)]

initial = data.copy()

for _ in range(10):
    for e in initial:
        # print(e)
        move(data, data.index(e), e[0]%(len(data)-1))
        # print(data)

for i in range(len(data)):
    if data[i][0] == 0:
        s1 = data[(i+1000)%len(data)][0]
        s2 = data[(i+2000)%len(data)][0]
        s3 = data[(i+3000)%len(data)][0]
        print(s1, s2, s3, s1+s2+s3)
        break