with open('day1.txt') as f:
    lines = [line.strip() for line in f]
position = 50
zeroCount = 0

for line in lines:
    if line[0] == "R":
        for i in range(int(line[1:])):
            position += 1
            if position % 100 == 0:
                zeroCount += 1
            position %= 100
    else:
        for i in range(int(line[1:])):
            position -= 1
            if position % 100 == 0:
                zeroCount += 1
            position %= 100  
print(zeroCount)      