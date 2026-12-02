inp = list(list([x for x in open("input.txt").readlines()])[0].strip())
pat = "roygbv"

def score(inp):
    ans = 0
    pos = 0
    for c in inp:
        off = (pat*2)[pos+1:].index(c) + 1
        ans += off
        pos = (pos + off) % len(pat)
    return ans

best = ""

for _ in range(len(inp)):
    opts = list(set(inp))
    cur = (0, "")
    for o in opts:
        s = score(best+o)
        if s > cur[0]:
            cur = (s, o)
    inp[inp.index(cur[1])] = ""
    best = best + cur[1]
    
print(score(best))
