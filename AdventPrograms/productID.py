import time

def readFile():
    print("Entering readFile function.\n")

    data = []

    with open('IDlist.txt', 'r', encoding="utf-8") as file:
        while True:
            char = file.read(1)
            if not char:
                break
            data.append(char)

        return data

def extractID(data):

    print("Entering extractID function.\n")
    uBound = []
    lBound = []
    counter = 0
    first = 0

    for c in data:
        if c == '-':
            dash = counter
        elif c == ',':
            comma = counter
            #first2 = dash - 1
            second = dash + 1
            #second2 = comma - 1

            lBound.append("".join(data[first:dash]))
            uBound.append("".join(data[second:comma]))
            first = comma + 1

        counter += 1

    return(lBound, uBound)

def checkValid(lower, upper):
    
    print("Entering checkValid function.\n")

    invalid = []

    for n in range(len(lower)):

        print(f"Lower bound: {lower[n]}\nUpper bound: {upper[n]}\n")

        if len(lower[n]) % 2 != 0 and len(upper[n]) % 2 != 0:
            continue
        
        lBound = int(lower[n]) 
        uBound = int(upper[n])
        currID = lBound

        time.sleep(2)

        while currID <= uBound:

            tempID = str(currID) 

            if len(tempID) % 2 != 0:
                continue

            mid = len(tempID) / 2
            mid = round(mid)

            print(f"Mid value: {mid}\n")

            first = tempID[:mid]
            second = tempID[mid:]

            print(f"First half: {first}\nSecond half: {second}\n")
            #time.sleep(2)

            if first == second:
                invalid.append(currID)
                print("Appended to total invalid ID's!\n")
                time.sleep(2)

            currID += 1

    return invalid


def addInvalid(invalid):

    print("Entering addInvalid function\n")

    total = 0

    for n in invalid:
        total += n

    return total

def main():

    rawID = readFile()
    time.sleep(2)
    bounds = extractID(rawID)
    time.sleep(2)
    invalid = checkValid(bounds[0], bounds[1])
    time.sleep(2)
    total = addInvalid(invalid)

    print(f"\nThe total is: {total}\n")


if __name__ == "__main__":
    main()
