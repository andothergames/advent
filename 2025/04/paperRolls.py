# --- Day 4: Printing Department ---

with open('0425input.txt', 'r') as file:
    shelves = file.readlines()

stack = ['..@.','@@.@','....']
rows = len(stack)
rolls = len(stack[0])
for row in range(rows):
    for roll in range(rolls):
        help(roll, stack[row])

def help(row):
    count = 0
    # if roll == 1 or roll == 2:




# def isRoll(x):
#     return x == '@'


# def countMiddleRows(shelves, row, roll):
#     rollCount = 0
#     if isRoll(shelves[row][roll - 1]):
#         rollCount += 1
#     if isRoll(shelves[row][roll + 1]):
#         rollCount += 1
#     if isRoll(shelves[row - 1][roll - 1]):
#         rollCount += 1
#     if isRoll(shelves[row - 1][roll]):
#         rollCount += 1
#     if isRoll(shelves[row - 1][roll + 1]):
#         rollCount += 1
#     if isRoll(shelves[row + 1][roll - 1]):
#         rollCount += 1
#     if isRoll(shelves[row + 1][roll]):
#         rollCount += 1
#     if isRoll(shelves[row + 1][roll + 1]):
#         rollCount += 1
#     return rollCount



# def main(shelves):
#     currentRow = 0 
#     rollCount = 0
#     gettableRolls = 0
#     while currentRow < len(shelves):
#         print(currentRow)
#         currentRoll = 0
#         while currentRoll < len(shelves[0]):
#             if shelves[currentRow][currentRoll] != '@':
#                 currentRoll += 1
#                 continue
#             if currentRow != 0 and currentRow != len(shelves) - 1 and currentRoll != 0 and currentRoll != len(shelves[0]) - 1:
#                 rollCount += countMiddleRows(shelves, currentRow, currentRoll)
#             if currentRow == 0 and currentRoll == 0:
#                 if isRoll(shelves[currentRow][currentRoll + 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll + 1]):
#                     rollCount += 1
#             if currentRow == 0 and currentRoll == len(shelves[0]) - 1:
#                 if isRoll(shelves[currentRow][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll - 1]):
#                     rollCount += 1
#             if currentRow == len(shelves) - 1 and currentRoll == 0:
#                 if isRoll(shelves[currentRow][currentRoll + 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll + 1]):
#                     rollCount += 1
#             if currentRow == len(shelves) - 1 and currentRoll == len(shelves[0]) - 1:
#                 if isRoll(shelves[currentRow][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll - 1]):
#                     rollCount += 1
#             if currentRow == 0 and currentRoll != 0 and currentRoll != len(shelves[0]) - 1:
#                 if isRoll(shelves[currentRow][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow][currentRoll + 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow + 1][currentRoll + 1]):
#                     rollCount += 1
#             if currentRow == len(shelves) - 1 and currentRoll != 0 and currentRoll != len(shelves[0]) - 1:
#                 if isRoll(shelves[currentRow][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow][currentRoll + 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll - 1]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll]):
#                     rollCount += 1
#                 if isRoll(shelves[currentRow - 1][currentRoll + 1]):
#                     rollCount += 1
#             currentRoll += 1
#             if rollCount < 4: 
#                 gettableRolls += 1
#             rollCount = 0
#         currentRow += 1
#     print(gettableRolls)


# # 2410 too high
# # 1557 too high
# main(data)
