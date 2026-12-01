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

sortedL = sorted(tuples, key=lambda value: value[1], reverse=True)
sortedS = sorted(tuples, key=lambda value: value[1])

# most common
print(int(sortedL[0][0]) * int(sortedL[1][0]) * int(sortedL[2][0]))

# least common
print(int(sortedS[0][0]) * int(sortedS[1][0]) * int(sortedS[2][0]))





