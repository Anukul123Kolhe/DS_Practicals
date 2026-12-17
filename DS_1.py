lib={
      'Anukul': ["A","B","C","D"],
      'Viraj': ["A","B","C"],
      'Swapnil': ["A"],
      'Aditya': [],
    }

l=len(lib)
print("Total no. of students borrowed books from library are:",l)
 
print("---Names of Students---")
for mem in lib:
    print(mem)

total_borrowed = sum(len(books) for books in lib.values())
avg_borrowed = total_borrowed / l

print(f"Average borrowed books per member: {avg_borrowed:.2f}")

count_A=0
count_B=0
count_C=0
count_D=0

for books in lib.values():
    for book in books:
        if book=="A":
         count_A+=1
        elif book=="B":
         count_B+=1
        elif book=="C":
         count_C+=1
        else:
         count_D+=1

counts=[count_A,count_B,count_C,count_D]

max_count=max(counts)
min_count=min(counts)

book_counts={
            "A":count_A,
            "B":count_B,
            "C":count_C,
            "D":count_D,
            }
max_book=max(book_counts,key=book_counts.get)
min_book=min(book_counts,key=book_counts.get)

print(f"Maximum borrowed book is {max_book} with count:",max_count)
print(f"Minimum borrowed book is {min_book} with count:",min_count)

for i,j in lib.items():
    if j==[]:
       print(f"Student '{i}' borrowed zero books from library")
    else:
       pass