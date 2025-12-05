with open('day3.txt') as f:
    lines = [line.strip() for line in f]

totalVoltage = 0

""" Part 1
for line in lines:
    largestFirst = int(line[0])
    firstIndex = 0
    for i in range(1, len(line)-1):
        if int(line[i]) > largestFirst:
            largestFirst = int(line[i])
            firstIndex = i
    largestSecond = int(line[firstIndex+1])
    secondIndex = firstIndex + 1
    for j in range(secondIndex+1, len(line)):
        if int(line[j]) > largestSecond:
            largestSecond = int(line[j])
            secondIndex = j
    totalVoltage += (largestFirst * 10) + largestSecond
print(totalVoltage)
"""
for line in lines:
    largest = []
    indexes = []
    for i in range(12):
        if len(indexes) == 0:
            start = 0
        else:
            start = indexes[-1]+1
                
        for j in range(start, len(line) - 11 + i):
            if len(indexes) == 0 or j == start:
                indexes.append(j)
                largest.append(int(line[j]))
            else:
                if largest[i] < int(line[j]):
                    largest[i] = int(line[j])
                    indexes[i] = j
    string = ""
    for part in largest:
        string += str(part)
    totalVoltage += int(string)
    print(string)
print(totalVoltage)