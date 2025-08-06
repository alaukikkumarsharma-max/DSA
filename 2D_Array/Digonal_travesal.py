p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
matrix=[]
for i in range(p):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
for a in range(len(matrix)):
    i=0
    while a<len(matrix):
        print(matrix[i][a])
        a+=1
        i+=1



