p=int(input("enter the row matrix1:"))
q=int(input("enter the colume matrix1:"))
matrix=[]
for i in range(p):
    row=[]
    for j in range(q):
        row.append(int(input()))
    matrix.append(row)
print(matrix)
dir = 0 # 0=east, 1=sount, 2=west, 3=north
i=0
j=0
while True:
    dir = (dir + matrix[i][j])%4
    if dir == 0:
        j+=1
    elif dir ==1:
        i+=1
    elif dir == 2:
        j-=1
    elif dir == 3:
        i-=1
    if i<0:
        i+=1
        break
    elif j<0:
        j+=1
        break
    elif i==len(matrix):
        i-=1
        break
    elif j==len(matrix[0]):
        j-=1
        break
print(i+1,j+1) #row and col where man exit


