
MAX = 99

def rotateLeft(left, current):

    counter = 0

    while left > 0:
        distance = current

        if left > distance:
            left = left - distance - 1

            if current != 0:
                counter += 1

            current = 99

        elif left <= distance:
            current = current - left
            left = 0

            if current == 0:
                counter += 1

    return [current, counter]

def rotateRight(right, current):

    counter = 0

    while right > 0:
        distance = MAX - current # 99 - 20 = 79

        if right > distance:
            right = right - distance - 1
            current = 0
            counter += 1
        elif right <= distance:
            current = current + right
            right = 0

    return [current, counter]

def readFile():
    with open('combinations.txt', 'r', encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]

    return lines
        
def main():

    #current = rotateRight(100, 50)
    #print(f"{current}")

    #current = rotateLeft(100, 50)
    #print(f"{current}")

    combinations = readFile()

    current = 50

    counter = 0

    for rotation in combinations:

        direction = rotation[0]
        numTimes = int(rotation[1:])
        
        if direction == 'R':
            pair = rotateRight(numTimes, current)
            current = pair[0]
            counter += pair[1]

        elif direction == 'L':
            pair = rotateLeft(numTimes, current)
            current = pair[0]
            counter += pair[1]

        print(f"The current is: {current}.\n")  

    print(f"The password is: {counter}.\n") 

if __name__ == "__main__":
    main()
