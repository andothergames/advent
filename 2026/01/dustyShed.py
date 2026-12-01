# multiply together the three IDs which appear most often

with open('0126input.txt', 'r') as file:
    data = [line.strip() for line in file.readlines()]


counts = {}

for n in data:
    if n in counts:
        counts[n] += 1
    else:
        counts[n] = 1
        
tuples = list(counts.items())

sorted = sorted(tuples, key=lambda value: value[1], reverse=True)

print(int(sorted[0][0]) * int(sorted[1][0]) * int(sorted[2][0]))




