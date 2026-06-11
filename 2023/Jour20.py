import Inputs.input as getInput
from collections import deque
from math import lcm

LOW = 0
HIGH = 1

OFF = 0
ON = 1

WATCH = ["vg", "nb", "vc", "ls"]
TO_LCM = {name: 0 for name in WATCH}

class Node():

    def __init__(self, name) -> None:
        self.name = name

    def __hash__(self) -> int:
        return hash(self.name)

class FlipFlop(Node):

    def __init__(self, name) -> None:
        super().__init__(name)
        self.state = OFF

    def process_pulse(self, pulse, parent, i):
        if pulse == LOW:
            self.state = 1 - self.state
            if self.state == ON:
                return HIGH
            else:
                return LOW

    def reset(self):
        self.state = OFF

class Conjunction(Node):

    def __init__(self, name) -> None:
        super().__init__(name)
        self.parents = {}

    def add_parent(self, parent):
        if not parent in self.parents:
            self.parents[parent] = LOW

    def process_pulse(self, pulse, parent, i):
        self.parents[parent] = pulse
        if LOW in self.parents.values():
            res = HIGH
        else:
            res = LOW
        # Detect cycle
        if self.name in WATCH:
            if res == HIGH:
                TO_LCM[self.name] = i + 1
        return res

    def reset(self):
        for p in self.parents:
            self.parents[p] = LOW

class Broadcast(Node):

    def __init__(self, name) -> None:
        super().__init__(name)

    def process_pulse(self, pulse, parent, i):
        return pulse

    def reset(self):
        pass

class Graph():

    def __init__(self):
        self.adjency = {}
        self.reverse_adjency = {}
        self.broadcast = None

    def add_edge(self, node1, node2):
        if self.broadcast is None and isinstance(node1, Broadcast):
            self.broadcast = node1
        if node1 not in self.adjency:
            self.adjency[node1] = []
        self.adjency[node1].append(node2)
        if isinstance(node2, Conjunction):
            node2.add_parent(node1)

    def exists_edge(self, node1, node2):
        if node1 not in self.adjency:
            return False
        return node2 in self.adjency[node1]

    def cycle(self, i):
        count = {LOW: 0, HIGH: 0}
        events = deque()
        events.append((None, LOW, self.broadcast))
        while len(events) > 0:
            event = events.popleft()
            source, pulse, dest = event
            if pulse is not None:
                count[pulse] += 1
                if dest in self.adjency:
                    res = dest.process_pulse(pulse, source, i)
                    for node in self.adjency[dest]:
                        events.append((dest, res, node))
        return count

# Construct graph
data = getInput.matriceBasique(" -> ")
g = Graph()
# Create nodes
nodes = {}
for source, dest in data:
    if source == "broadcaster":
        node = Broadcast(source)
        nodes[source] = node
    elif source[0] == '%':
        # FlipFlop
        source = source[1:]
        node = FlipFlop(source)
        nodes[source] = node
    elif source[0] == '&':
        # Conjunction
        source = source[1:]
        node = Conjunction(source)
        nodes[source] = node

# Add edges
for source, dest in data:
    if source[0] in ['%', '&']:
        source = source[1:]
    dest = dest.split(", ")
    for dest_node in dest:
        try:
            g.add_edge(nodes[source], nodes[dest_node])
        except KeyError:
            g.add_edge(nodes[source], dest_node)


def solve_a():
    count = {LOW: 0, HIGH: 0}
    for i in range(1000):
        res = g.cycle(i)
        count[LOW] += res[LOW]
        count[HIGH] += res[HIGH]
    # Reset graph for part 2
    for node in nodes.values():
        node.reset()
    return count[LOW] * count[HIGH]


def solve_b():
    i = 0
    while True:
        g.cycle(i)
        if all(TO_LCM.values()):
            return lcm(*TO_LCM.values())
        i += 1



print("=-=-=-=-= AoC 2023 Day 20 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())