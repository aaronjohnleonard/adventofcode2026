with open("input.txt") as f:
    inp = f.readlines()
    inp = list(map(list,inp))

count = 0

for l, line in enumerate(inp):
    print(l)
    for c,char in enumerate(line):
        if char == ".":
            continue
        for c1 in range(1, len(line)-c):
            if line[c+c1] == ".":
                continue
            try:
                if inp[l+c1][c] == "#" and inp[l+c1][c+c1] == "#":
                    count +=1
            except:
                pass

print(count)
        