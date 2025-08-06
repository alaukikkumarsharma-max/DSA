a=[]
n=int(input("enter no. of Row and column:"))
for i in range(n):
    b=[]
    for j in range(n):
        j=int(input("Enter Number in pocket ["+str(i)+"["+str(j)+"]"))
        b.append(j)
    a.append(b)
print("matrix is......")
for i in range(n):
    for j in range(n):
        print(a[i][j],end=" ")
    print()
f=0
for i in range(n):
    min=a[i][0]
    c=0
    for j in range(n):
        if a[i][j]<min:
            min=a[i][j]
            c=j
    max=a[0][c]
    for k in range(n):
        if a[k][c]>max:
            max=a[k][c]
    if min==max:
        print("saddle point matric is",min)
        f=1
if f==0:
    print("No saddle point ")