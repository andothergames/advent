# (r), orange (o), yellow (y), green (g), blue (b), and violet (v)

with open('0226input.txt', 'r') as file:
    data = list(file.read())
    
    
count = 0
currentPoint = 'r'

points = ['x', 'r', 'o', 'y', 'g', 'b', 'v']

for i in data:
    
    currentIndex = points.index(currentPoint)
    nextIndex = points.index(i)
    
    if currentIndex == nextIndex:
        count += 6
    if currentIndex < nextIndex:
        count += (nextIndex - currentIndex)
    if currentIndex > nextIndex:
        count += (6 - (currentIndex - nextIndex))
        
    currentPoint = i


print(count)