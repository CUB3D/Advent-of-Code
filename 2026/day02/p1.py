inp = list([x for x in open("input.txt").readlines()])[0].strip()
pat = "roygbv"

pos = 0
ans = 0

for c in inp:
    off = (pat*2)[pos+1:].index(c) + 1
    ans += off
    pos = (pos + off) % len(pat)

print(ans)
