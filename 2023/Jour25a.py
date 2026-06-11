from typing import Any
import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from collections import deque
from queue import PriorityQueue
from Modules.map import *
from itertools import combinations
import numpy as np
import graphviz

data = getInput.matriceDoubleSplit(': ', ' ')
print(data)

dot = graphviz.Graph(comment='AoC 25')
for line in data:
    dot.node(line[0][0])
for source, dest in data:
    for d in dest:
        print(source[0], d)
        dot.edge(source[0], d)
dot2 = dot.unflatten(stagger=3)
dot2.view()
