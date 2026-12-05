from collections import defaultdict
inp = list([x.strip() for x in open("input.txt").readlines()])


def match(base, sub):
    sub_lengthed = (sub*len(base))[:len(base)]
    matched = 0
    for c1,c2 in zip(base, sub_lengthed):
        if c1 == '?':
            matched += 1
            continue
        if c1 != c2:
            return matched
        else:
            matched += 1
    return matched

ans = 0
for base in inp:
    chars = list(set(base))
    if '?' in chars:
        chars.remove("?")
    if len(chars) == 0:
        ans += 1
        continue

    best = (99999, "")
    searching = [""]
    sub = ""

    while len(searching) > 0:
        sub = searching.pop()
        if len(sub) >= len(base):
            continue
        if (len(sub) + 1) >= best[0]:
            continue
        for c in chars:
            tmp = match(base, sub + c)
            if tmp == len(base):
                if len(sub+c) < best[0]:
                    best = (len(sub+c), sub+c)
            else:
                # worth nothing
                if tmp == 0:
                    continue
                else:
                    # progress
                    searching.insert(0, sub+c) 
    print(base, "::", best[0])
    ans += best[0]
print(ans)

