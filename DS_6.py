h = [[] for i in range(10)]

while True:
    print("\n1.Insert  2.Search  3.Delete  4.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        index = key % 10

        for pair in h[index]:
            if pair[0] == key:
                pair[1] = value
                break
        else:
            h[index].append([key, value])

        print("Inserted")

    elif ch == 2:
        key = int(input("Enter key: "))
        index = key % 10

        for pair in h[index]:
            if pair[0] == key:
                print("Value:", pair[1])
                break
        else:
            print("Key not found")

    elif ch == 3:
        key = int(input("Enter key: "))
        index = key % 10

        for pair in h[index]:
            if pair[0] == key:
                h[index].remove(pair)
                print("Deleted")
                break
        else:
            print("Key not found")

    else:
        break
else:
    print("Invalid choice entered")