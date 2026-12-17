undo = []
redo = []
doc = ""

while True:
    print("\n1. Make Change")
    print("2. Undo")
    print("3. Redo")
    print("4. Display Document")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        undo.append(doc)
        doc = input("Enter new document text: ")
        print("Change made.")

    elif ch == 2:
        if len(undo) > 0:
            redo.append(doc)
            doc = undo.pop()
            print("Undo performed.")
        else:
            print("Nothing to undo")

    elif ch == 3:
        if len(redo) > 0:
            undo.append(doc)
            doc = redo.pop()
            print("Redo performed.")
        else:
            print("Nothing to redo")

    elif ch == 4:
        print("Document:", doc)

    elif ch == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")