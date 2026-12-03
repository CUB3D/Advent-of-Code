inpu = open("input").readlines()
grid = [[x for x in y.strip()] for y in inpu]

h = len(grid)
w = len(grid[0])

def g(xxx, yyy):
    if xxx < 0 or yyy < 0: 
        return ''
    if yyy >= h or xxx >= w:
        return ''
    return grid[yyy][xxx]

def d(grd2):
    for yy in range(h):
            print("".join(grd2[yy]))

def test(xx, yy):
    c = 0
    for s in range(1, w):
        if g(xx, yy) == '#' and g(xx + s, yy) == '#' and g(xx, yy + s) == '#' and g(xx + s, yy + s) == '#':
            c += 1
    return c

ans = 0
for xx in range(w):
    for yy in range(h):
        ans += test(xx, yy)

print(ans)

