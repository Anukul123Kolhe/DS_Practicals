n = int(input("Enter number of customer IDs: "))
a = []

for i in range(n):
    x = int(input("Enter customer ID: "))
    a.append(x)

key = int(input("Enter ID to search: "))

for i in range(n):
    if a[i] == key:
        print("Linear Search: ID found at index:", i)
        break
else:
    print("Linear Search: ID not found")

a.sort()

print("Sorted List:", a)

low = 0
high = n - 1

while low <= high:
    mid = (low + high) // 2

    if a[mid] == key:
        print("Binary Search: ID found at index:", mid)
        break

    elif key < a[mid]:
        high = mid - 1

    else:
        low = mid + 1
else:
    print("Binary Search: ID not found")