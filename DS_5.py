queue = []

while True:
    print("\n1. Add Event")
    print("2. Process Event")
    print("3. Display Pending Events")
    print("4. Cancel Event")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        event = input("Enter event: ")
        queue.append(event)
        print("Event added")

    elif ch == 2:
        if len(queue) > 0:
            print("Processed Event:", queue.pop(0))
        else:
            print("Queue is empty")

    elif ch == 3:
        if len(queue) == 0:
            print("No pending events")
        else:
            print("Pending Events:", queue)

    elif ch == 4:
        event = input("Enter event to cancel: ")

        if event in queue:
            queue.remove(event)
            print("Event cancelled")
        else:
            print("Event not found")

    elif ch == 5:
        break

    else:
        print("Invalid choice")