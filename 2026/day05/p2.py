from collections import defaultdict
from itertools import product

inp = open("input.txt").read().strip()
acts = []
for e in inp.split(" "):
    e = e .replace("[", "")
    e = e .replace("]", "")
    if e == "oct":
        acts.append(("o", ))
    elif e == "bksp":
        acts.append(("b", ))
    else:
        if e[0] == "*":
            acts.append(("*", int(e[1:])))
        elif e[0] == "/":
            acts.append(("/", int(e[1:])))
        elif "->" in e:
            p = e.split("->")
            acts.append((">", int(p[0]), int(p[1])))
        else:
            acts.append(("n", int(e)))

def sim(n, act):
    mode  = act[0]
    if mode == "n":
        if n == "0":
            return str(act[1])
        else:
            return n + str(act[1])
    elif mode == "*":
        return str(act[1] * int(n))
    elif mode == "/":
        return str(int(n) // act[1])
    elif mode == "b":
        if len(n) == 1:
            return "0"
        else:
            return n[:-1]
    elif mode == "o":
        return str(int(oct(int(n))[2:]))
    elif mode == ">":
        return n.replace(str(act[1]), str(act[2]))
    
nums = set()    
nums.add(0)
while True:
    found = False
    new_nums = set()
    # 1 more press
    for n in nums:
        for x in acts:
            new_n = sim(str(n), x)
            if len(new_n) > 4:
               continue
            new_n = new_n
            if int(new_n) not in nums:
                print(n, new_n, x)
                new_nums.add(int(new_n))
                found = True
    for n in new_nums:
        nums.add(n)
    if not found:
        break
print(sum(nums))

