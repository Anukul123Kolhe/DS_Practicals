n=int(input("Enter no. of elements:"))
a=[]

for i in range(n):
    x=int(input(f"Enter number {i+1}:"))
    a.append(x)

b=a.copy()

print("The unsorted list:",a)
n=len(a)

print("---Selection Sort-")
for i in range(n):
    min = i
    for j in range(i+1, n):
        if a[j] < a[min]:
            min = j

    a[i], a[min] = a[min], a[i]

print("The sorted list:",a)


print("---Bubble Sort---")
for i in range(n-1):
    for j in range(n-i-1):
        if (b[j]>b[j+1]):
            b[j+1],b[j] =b[j],b[j+1]

print("Sorted List:",b)