s=input()
mylist=[]
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        mylist.append(s[i:j])
print(mylist)
for i in mylist:
    j=i[::-1]
    if i==j:
        mylist[mylist.index(i)]="Yes"
    else:
        mylist[mylist.index(i)]="No"
print(mylist)

    # a=0
    # b=len(i)-1
    # count=0
    # while a <= b:
    #     if i[a] == i[b]:
    #         a = a + 1
    #         b = b - 1
    #         count=count+1
    # if count==len(i)//2:
    #     print("Yes")