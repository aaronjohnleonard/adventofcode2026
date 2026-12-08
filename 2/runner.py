with open("input.txt") as f:
    inp = f.readlines()[0]

steps = 0
counts = {
    0: 0,
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
}

inp = inp.replace("r","0")
inp = inp.replace("o","1")
inp = inp.replace("y","2")
inp = inp.replace("g","3")
inp = inp.replace("b","4")
inp = inp.replace("v","5")
print(inp)

cur = 0
for p in inp:
    p_int = int(p)
    counts[p_int] += 1
    if p_int > cur:
        steps += p_int - cur
    else:
        steps += 6-cur+p_int
    cur = p_int
print(steps)
print(counts)
