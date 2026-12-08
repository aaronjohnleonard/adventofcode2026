ids = []
with open("input.txt") as f:
    ids = f.readlines()

counts = {}

for i in ids:
    if int(i.strip()) in counts:
        counts[int(i.strip())] = counts[int(i.strip())] + 1
    else:
        counts[int(i.strip())] = 1

print(counts)

first = {"id": 0, "count": 0}
second = {"id": 0, "count": 0}
third = {"id": 0, "count": 0}

last =  {"id": 0, "count": 999}
lastt =  {"id": 0, "count": 999}
lasttt =  {"id": 0, "count": 999}

for i,c in counts.items():
    if c >= first['count']:
        third = second
        second = first
        first = {"id":i, "count":c}
        continue
    if c >= second['count']:
        third = second
        second = {"id":i, "count":c}
        continue
    if c >= third['count']:
        third = {"id":i, "count":c}
        continue


    if c <= last['count']:
        lasttt = lastt
        lastt = last
        last = {"id":i, "count":c}
        continue
    if c <= lastt['count']:
        lasttt = lastt
        lastt = {"id":i, "count":c}
        continue
    if c <= lasttt['count']:
        lasttt = {"id":i, "count":c}
        continue

print("max: ", first['id'] * second['id'] * third['id'])
print("min: ", last['id'] * lastt['id'] * lasttt['id'])