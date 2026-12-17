class Node:
    def __init__(self, city, pop):
        self.city = city
        self.pop = pop
        self.left = None
        self.right = None


def insert(root, city, pop):
    if root is None:
        return Node(city, pop)
    if city < root.city:
        root.left = insert(root.left, city, pop)
    elif city > root.city:
        root.right = insert(root.right, city, pop)
    else:
        root.pop = pop
    return root


def search(root, city):
    count = 0
    while root:
        count += 1
        if city == root.city:
            return root, count
        elif city < root.city:
            root = root.left
        else:
            root = root.right
    return None, count


def delete(root, city):
    if root is None:
        return None
    if city < root.city:
        root.left = delete(root.left, city)
    elif city > root.city:
        root.right = delete(root.right, city)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        temp = root.right
        while temp.left:
            temp = temp.left
        root.city, root.pop = temp.city, temp.pop
        root.right = delete(root.right, temp.city)
    return root


def display(root):
    if root:
        display(root.left)
        print(root.city, root.pop)
        display(root.right)


def reverse(root):
    if root:
        reverse(root.right)
        print(root.city, root.pop)
        reverse(root.left)


def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


root = None

while True:
    print("\n1.Add  2.Delete  3.Update")
    print("4.Ascending  5.Descending")
    print("6.Search  7.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        c = input("Enter city: ")
        p = int(input("Enter population: "))
        root = insert(root, c, p)

    elif ch == 2:
        c = input("Enter city: ")
        root = delete(root, c)

    elif ch == 3:
        c = input("Enter city: ")
        node, n = search(root, c)
        if node:
            node.pop = int(input("Enter new population: "))
        else:
            print("City not found")

    elif ch == 4:
        display(root)

    elif ch == 5:
        reverse(root)

    elif ch == 6:
        c = input("Enter city: ")
        node, n = search(root, c)
        if node:
            print(node.city, node.pop)
        else:
            print("City not found")
        print("Comparisons:", n)
        print("Maximum comparisons:", height(root))

    elif ch == 7:
        break