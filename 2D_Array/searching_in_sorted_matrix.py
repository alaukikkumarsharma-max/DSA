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
x=int(input())
i=0
j=len(a)-1
while j>=0 and i<len(a):
    if x==a[i][j]:
        print(i,j)
        break
    elif x>a[i][j]:
        i+=1
    else:
        j-=1
print("not found")