a=input()
mylist=[]
mylist.append(a[0])
for i in range(1,len(a)):
    if mylist[-1]!=a[i]:
        mylist.append(a[i])
print(mylist)
st=""
st=st+a[0]
count=1
for i in range(1,len(a)):
    if st[-1]==a[i]:
        count=count+1
    elif st[-1]!=a[i]:
        if count!=1:
            st=st+str(count)+a[i]
        else:
            st=st+a[i]
        count=1
st=st+str(count)
print(st)
