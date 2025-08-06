p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
s=int(input("enter shell:"))
tr=int(input("enter the no of travers:"))
matrix=[]
for i in range(p):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
#oneD
minr=s-1
minc=s-1
maxr=len(matrix)-s
maxc=len(matrix[0])-s
onsD=[]
lenght= 2*(maxr-minr + maxc-minc)
for i in range(maxc):
    onsD.append(matrix[minr][i])
for i in range(minr,maxr+1):
    onsD.append(matrix[i][minc])
for i in range(minc+1,maxc+1):
    onsD.append(matrix[maxr][i])
for i in range(maxr-1,minr-1,-1):
    onsD.append(matrix[i][maxc])



