p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
matrix=[]
for i in range(p):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
minr=0
minc=0
maxr=p-1
maxc=q-1
t=p*q
count=0
while count<t:
    if count < t:
        for i in range(minr,maxr+1):
            print(matrix[i][minc])
            count +=1
    if count < t:
        for i in range(minc+1,maxc+1):
            print(matrix[maxr][i])
            count +=1
    if count < t:
        for i in range(maxr-1,minr-1,-1):
            print(matrix[i][maxc])
            count +=1
    if count < t:
        for i in range(maxc-1,0,-1):
            print(matrix[minr][i])
            count += 1
    minr += 1
    minc += 1
    maxr -= 1
    maxc -= 1



