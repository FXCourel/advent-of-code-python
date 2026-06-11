import Inputs.input as getInput
from Modules.convert_str_array_to_int import convert_str_array_to_int
from Modules.map import *


automates = {}
indexes = {"x": 0, "m": 1, "a": 2, "s": 3}
MAX = 4000


class Test:

    def __init__(self, entry, operator, condition):
        self.entry = entry
        self.operator = operator
        self.condition = condition
        if operator == '>':
            self.func = lambda x: x > condition
        elif operator == '<':
            self.func = lambda x: x < condition

    def process(self, item):
        return self.func(item[self.entry])

    def process_range(self, rang):
        i = indexes[self.entry]
        lo, hi = rang[i]
        if self.operator == '>':
            if lo > self.condition:
                return rang, None
            elif hi <= self.condition:
                return None, rang
            else:
                tab_proc = [rang[j] for j in range(4)]
                tab_next = [rang[j] for j in range(4)]
                tab_proc[i] = (self.condition + 1, hi)
                tab_next[i] = (lo, self.condition)
                return tuple(tab_proc), tuple(tab_next)
        elif self.operator == '<':
            if hi < self.condition:
                return rang, None
            elif lo >= self.condition:
                return None, rang
            else:
                tab_proc = [rang[j] for j in range(4)]
                tab_next = [rang[j] for j in range(4)]
                tab_proc[i] = (lo, self.condition - 1)
                tab_next[i] = (self.condition, hi)
                return tuple(tab_proc), tuple(tab_next)

    def __str__(self):
        return f"{self.entry} {self.operator} {self.condition}"


class Automate:

    def __init__(self, name, conditions : list[Test], rewards: list[str]):
        self.name = name
        self.conditions = conditions
        self.rewards = rewards

    def process(self, item):
        for i in range(len(self.conditions)):
            if self.conditions[i].process(item):
                reward = self.rewards[i]
                if reward == 'R':
                    return False
                elif reward == 'A':
                    return True
                else:
                    return automates[reward].process(item)


    def __str__(self):
        return str(self.conditions)

data = getInput.colonneBasique()

def score(rang):
    return (rang[0][1] - rang[0][0] + 1) * (rang[1][1] - rang[1][0] + 1) * (rang[2][1] - rang[2][0] + 1) * (rang[3][1] - rang[3][0] + 1)

def process_range(automate: str, rang):
    if automate == 'A':
        return score(rang)
    elif automate == 'R':
        return 0
    acc = 0
    automate: Automate = automates[automate]
    for i in range(len(automate.conditions)):
        test: Test = automate.conditions[i]
        iter_range, next_range = test.process_range(rang)
        if iter_range is not None:
            acc += process_range(automate.rewards[i], iter_range)
        if next_range is not None:
            rang = next_range
        else:
            break
    return acc


def solve_a():
    solution = 0
    process_automate = True
    for line in data:
        if process_automate:
            if line == "":
                process_automate = False
                continue
            rewards = []
            conditions = []
            separation = line.index("{")
            name, rules = line[:separation].strip(), line[separation+1:-1]
            rules = rules.split(",")
            for i in range(len(rules)):
                rules[i] = rules[i].split(":")
                if len(rules[i]) >= 2:
                    rewards.append(rules[i][1])
                    type = rules[i][0][0]
                    op = rules[i][0][1]
                    number = rules[i][0][2:]
                    conditions.append(Test(type, op, int(number)))
                else:
                    rewards.append(rules[i][0])
                    conditions.append(Test('x', '>', -1))
            automates[name] = Automate(name, conditions, rewards)

        else:
            # Process item
            numbers = line[1:-1].split(',')
            dic = {}
            for i in range(len(numbers)):
                numbers[i] = numbers[i].split('=')
                dic[numbers[i][0]] = int(numbers[i][1])
            if automates["in"].process(dic):
                solution += sum(dic.values())
    return solution


def solve_b():
    process_automate = True
    for line in data:
        if process_automate:
            if line == "":
                process_automate = False
                continue
            rewards = []
            conditions = []
            separation = line.index("{")
            name, rules = line[:separation].strip(), line[separation+1:-1]
            rules = rules.split(",")
            for i in range(len(rules)):
                rules[i] = rules[i].split(":")
                if len(rules[i]) >= 2:
                    rewards.append(rules[i][1])
                    type = rules[i][0][0]
                    op = rules[i][0][1]
                    number = rules[i][0][2:]
                    conditions.append(Test(type, op, int(number)))
                else:
                    rewards.append(rules[i][0])
                    conditions.append(Test('x', '>', -1))
            automates[name] = Automate(name, conditions, rewards)

        else:
            ranges = ((1, 4000), (1, 4000), (1, 4000), (1, 4000))
            return process_range("in", ranges)



print("=-=-=-=-= AoC 2023 Day 19 =-=-=-=-=")
print("Part 1:", solve_a())
print("Part 2:", solve_b())