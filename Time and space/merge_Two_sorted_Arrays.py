a=list(map(int,input().split()))
b=list(map(int,input().split()))
a.sort()
b.sort()
print(a)
print(b)
i=0
j=0
mylist=[]
while i<len(a) and j<len(b):
    if a[i]<b[j]:
        mylist.append(a[i])
        i+=1
    if b[j]<a[i]:
        mylist.append(b[j])
        j+=1
    if b[j]==a[i]:
        mylist.append(a[i])
        mylist.append(b[j])
        i+=1
        j+=1
while i<len(a):
        mylist.append(a[i])
        i += 1
while j<len(b):
        mylist.append(b[j])
        j += 1
print(mylist)