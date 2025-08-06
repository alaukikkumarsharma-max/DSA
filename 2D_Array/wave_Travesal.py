p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
matrix=[]
for i in range(q):
    row=[]
    for j in range(p):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
for i in range(q):
    if i%2==0:
        for j in matrix[i]:
            print(j)
    else:
        for k in range((len(matrix[i])-1),-1,-1):
            print(matrix[i][k])
