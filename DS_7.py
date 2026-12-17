h = [-1] * 10

while True:
    print("\n1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        key = int(input("Enter key: "))
        index = key % 10

        for i in range(10):
            pos = (index + i) % 10

            if h[pos] == key:
                print("Key already exists")
                break

            if h[pos] == -1 or h[pos] == -2:
                h[pos] = key
                print("Inserted")
                break
        else:
            print("Hash table is full")

    elif ch == 2:
        key = int(input("Enter key: "))
        index = key % 10

        for i in range(10):
            pos = (index + i) % 10

            if h[pos] == key:
                print("Key found at index:", pos)
                break

            if h[pos] == -1:
                print("Key not found")
                break
        else:
            print("Key not found")

    elif ch == 3:
        key = int(input("Enter key: "))
        index = key % 10

        for i in range(10):
            pos = (index + i) % 10

            if h[pos] == key:
                h[pos] = -2
                print("Key deleted")
                break

            if h[pos] == -1:
                print("Key not found")
                break
        else:
            print("Key not found")

    elif ch == 4:
        for i in range(10):
            print(i, ":", h[i])

    elif ch == 5:
        break