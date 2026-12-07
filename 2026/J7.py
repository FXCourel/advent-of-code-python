import Inputs.input as getInput
from Modules.convert_str_array_to_int import *
from Modules.map import *
import re
import z3

class Instruction:

    def __init__(self, string):
        self.coords = None
        self.string = string

    def add_to_visited(self, visited: set[str], step: int = 0):
        # print(" " * step + f"Visitng {self.string}")
        visited.add(self.string)

    def is_visited(self, visited: set[str]):
        return self.string in visited

    def resolve(self, dic: dict[str, Instruction], visited: set[str], step: int = 0):
        self.add_to_visited(visited, step)
        return self.coords

class At(Instruction):

    def __init__(self, string, x, y):
        super().__init__(string)
        self.coords = (x, y)

class From(Instruction):
    def __init__(self, string, source: str, dx: int, dy: int):
        super().__init__(string)
        self.source = source
        self.dx = dx
        self.dy = dy

    def resolve(self, dic, visited, step):
        self.add_to_visited(visited, step)
        if self.coords:
            return self.coords
        for instr in dic[self.source]:
            if not instr.is_visited(visited):
                src_x, src_y = instr.resolve(dic, visited, step + 1)
                self.coords = (src_x + self.dx, src_y + self.dy)
                return self.coords

        raise RuntimeError(f"Could not resolve {self.string} from {self}, may be a loop")

class Between(Instruction):

    def __init__(self, string, srcA: str, srcB: str):
        super().__init__(string)
        self.srcA = srcA
        self.srcB = srcB

    def resolve(self, dic, visited, step):
        self.add_to_visited(visited, step)
        if self.coords:
            return self.coords
        for instrA in dic[self.srcA]:
            if not instrA.is_visited(visited):
                srcA_x, srcA_y = instrA.resolve(dic, visited, step + 1)
                for instrB in dic[self.srcB]:
                    if not instrB.is_visited(visited):
                        srcB_x, srcB_y = instrB.resolve(dic, visited, step + 1)
                        self.coords = ((srcA_x + srcB_x) // 2, (srcA_y + srcB_y) // 2)
                        return self.coords

        raise RuntimeError(f"Could not resolve {self.string} from {self}, may be a loop. {self.srcA}:{dic[self.srcA]}, {dic[self.srcB]}")

# srcA is the middle point, srcB should be the other end
class Alignment(Between):

    def resolve(self, dic, visited, step):
        self.add_to_visited(visited, step)
        if self.coords:
            return self.coords
        for instrA in dic[self.srcA]:
            if not instrA.is_visited(visited):
                srcA_x, srcA_y = instrA.resolve(dic, visited, step + 1)
                for instrB in dic[self.srcB]:
                    if not instrB.is_visited(visited):
                        srcB_x, srcB_y = instrB.resolve(dic, visited, step + 1)
                        # srcA is middle, so reverse the equation
                        dx = srcA_x - srcB_x
                        dy = srcA_y - srcB_y
                        self.coords = (srcA_x + dx, srcA_y + dy)
                        return self.coords

        raise RuntimeError(f"Could not resolve {self.string} from {self}, may be a loop")


def build_graph() -> dict[str, list[Instruction]]:

    def add_instruction(dic, name, instruction):
        if name in dic:
            dic[name].append(instruction)
        else:
            dic[name] = [instruction]

    data = getInput.colonneBasique()

    instructions = {}

    RE_AT = re.compile(r"(\w+) is at ([0-9]+),([0-9]+)")
    RE_FROM = re.compile(r"(\w+) is ([-+][0-9]+),([-+][0-9]+) from (\w+)")
    RE_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")

    for line in data:
        if (m := re.match(RE_AT, line)):
            add_instruction(instructions, m.group(1), At(m.group(0), int(m.group(2)), int(m.group(3))))
        elif (m := re.match(RE_FROM, line)):
            add_instruction(instructions, m.group(1), From(m.group(0), m.group(4), int(m.group(2)), int(m.group(3))))
            add_instruction(instructions, m.group(4), From(m.group(0), m.group(1), -int(m.group(2)), -int(m.group(3))))
        elif (m := re.match(RE_BETWEEN, line)):
            add_instruction(instructions, m.group(1), Between(m.group(0), m.group(2), m.group(3)))
            add_instruction(instructions, m.group(2), Alignment(m.group(0), m.group(1), m.group(3)))
            add_instruction(instructions, m.group(3), Alignment(m.group(0), m.group(1), m.group(2)))
        else:
            print(f"No match for line \"{line}\"")

    return instructions

def build_z3_system() -> dict[str, list[Instruction]]:

    data = getInput.colonneBasique()

    RE_AT = re.compile(r"(\w+) is at ([0-9]+),([0-9]+)")
    RE_FROM = re.compile(r"(\w+) is ([-+][0-9]+),([-+][0-9]+) from (\w+)")
    RE_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")

    system = z3.Solver()

    variables = {}

    def var(name):
        vx = f"{name}_x"
        vy = f"{name}_y"
        if vx not in variables:
            variables[vx] = z3.Real(vx)
            variables[vy] = z3.Real(vy)
        return variables[vx], variables[vy]

    for line in data:
        if (m := re.match(RE_AT, line)):
            nx, ny = var(m.group(1))
            x = int(m.group(2))
            y = int(m.group(3))
            system.add(nx == x)
            system.add(ny == y)

        elif (m := re.match(RE_FROM, line)):
            nx, ny = var(m.group(1))
            ox, oy = var(m.group(4))
            dx = int(m.group(2))
            dy = int(m.group(3))
            system.add(nx == ox + dx)
            system.add(ny == oy + dy)
        elif (m := re.match(RE_BETWEEN, line)):
            nx, ny = var(m.group(1))
            ax, ay = var(m.group(2))
            bx, by = var(m.group(3))
            system.add(nx == (ax + bx) / 2)
            system.add(ny == (ay + by) / 2)
        else:
            print(f"No match for line \"{line}\"")

    return system


def solve_a():

    tree = build_graph()

    shovel_pos = tree["SHOVEL"][0].resolve(tree, set(), 0)
    return f"{shovel_pos[0]},{shovel_pos[1]}"


def solve_b():

    system = build_z3_system()

    system.check()
    model = system.model()

    shovel_x = model[z3.Real("X_x")]
    shovel_y = model[z3.Real("X_y")]
    return f"{shovel_x},{shovel_y}"


print("=-=-=-=-= AoC 2026 Day 7 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())
