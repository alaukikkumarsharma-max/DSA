p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
matrix=[]
for i in range(p):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
for i in range(len(matrix)):
    for j in range(i,len(matrix[0])):
        temp=matrix[i][j]
        matrix[i][j]=matrix[j][i]
        matrix[j][i]=temp
for i in range(len(matrix)):
    matrix[i].reverse()
print(matrix)