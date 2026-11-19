print("Half pyramid Patter of Stars (*):")
n = int(input("enter the umber of rows: "))

for i in range(n):
    #outer loop to handle number of rows
    for j in range(i+1):
        #display result
        print("* ", end="")

    print()







rows = int(input("Please enter total number of rows :"))
number = 1
print("Floyd's Triangle")
#outer looop for number of rows
for i in range(1, rows + 1):
    #inner loop for number of columns
    for j in range(1, i + 1):
        print(number, end = '  ')
        number = number + 1
    print()







rowSize = int(input("enter the number of rows: "))
if rowSize%2==0: #conditions
    halfDiamRow = int(rowSize/2)
else:
    halfDiamRow = int(rowSize/2)+1
space = halfDiamRow-1
for i in range(1, halfDiamRow+1):
    for j in range(1, space+1):
        print(end=" ")
    space = space-1
    num = 1
    for j in range(2*i-1):
        print(end=str(num))
        num = num+1
    print()
space = 1
for i in range(1, halfDiamRow):
    for j in range(1, space+1):
        print(end=" ")
    space = space+1
    num =  1
    for j in range(1, 2*(halfDiamRow-i)):
        print(end=str(num))
        num = num+1
    print()