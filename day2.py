with open('day2.txt') as file:
    ids = file.readline().split(",")
invalidCount = 0
for id in ids:
    start = int(id.split("-")[0])
    end = int(id.split("-")[1])
    """ Part 1
    for i in range(start, end+1):
        strNum = str(i)
        if len(strNum) % 2 == 0:
            mid = len(strNum) // 2
            firstHalf = strNum[:mid]
            secondHalf = strNum[mid:]
            if firstHalf == secondHalf:
                invalidCount += i
    """

    """ Part 2 """

    for i in range(start, end+1):
        for j in range(1, len(str(i))//2+1):
            temp = str(i)
            part = str(i)[:j]
            if len(temp) % len(part) == 0:
                while temp != "":
                    if temp[0:len(part)] == part:
                        temp = temp[len(part):]
                    else:
                        break
                if temp == "":
                    invalidCount += i
                    print(i, part)
                    break
            
            
    
print(invalidCount)