from typing import Any
import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque
from queue import PriorityQueue
from Modules.map import *
from itertools import combinations
import numpy as np
from z3 import Int, Solver, sat

data = getInput.matriceDoubleSplit('@ ', ', ')
convert_str_array_to_int(data)
print(data)

solv = Solver()
x, y, z, vx, vy, vz = Int('x'), Int('y'), Int('z'), Int('vx'), Int('vy'), Int('vz')
for i,e in enumerate(data):
    t = Int(f't{i}')
    px, py, pz = e[0]
    vpx, vpy, vpz = e[1]
    solv.add(x + t*vx == px + t*vpx)
    solv.add(y + t*vy == py + t*vpy)
    solv.add(z + t*vz == pz + t*vpz)
    solv.add(t >= 0)
if solv.check() == sat:
    m = solv.model()
    x = m.eval(x).as_long()
    y = m.eval(y).as_long()
    z = m.eval(z).as_long()
    print(x + y + z)