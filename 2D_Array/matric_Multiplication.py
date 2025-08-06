p=int(input("enter the row matrix1:"))
n=int(input("enter the colume matrix1: and row matrix2:"))
q=int(input("enter the colume matrix2:"))
matrix1=[]
for i in range(n):
    row=[]
    for j in range(p):
        row.append(int(input()))
    matrix1.append(row)
print(matrix1)
matrix2=[]
for i in range(q):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix2.append(row)
print(matrix2)
result=[]
for i in range(q):
    row=[]
    for j in range(q):
        row.append(0)
    result.append(row)
for i in range(p):
    for j in range(q):
        for k in range(n):
            result[i][j]=result[i][j] + matrix1[i][k] * matrix2[k][j]
print(result)



