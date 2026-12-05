from collections import defaultdict
inp = list([x.strip() for x in open("input.txt").readlines()])

def match(base, sub):
    #print(base, sub)
    tmp = len(base) // len(sub)
    sub_lengthed = (sub*(1+tmp))[:len(base)]
    matched = 0
    for c1,c2 in zip(base, sub_lengthed):
        if c1 == '?' or c2 == '?':
            matched += 1
            continue
        if c1 != c2:
            return matched
        else:
            matched += 1
    return matched

base = "".join(inp)

# find potentials
pots = set()
for n in range(1, len(base)):
    if match(base, base[:n]) == len(base):
        pots.add(base[:n])
        print(base[:n])
pots = list(pots)
pots = sorted(pots, key=lambda x: len(x))
# answer is smallest with no ?
for x in pots:
    tmp = x.replace("?", "")
    # has non ? chars
    if len(tmp) > 0:
        print(x)
        print(len(x))
        break

