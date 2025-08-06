a=input()
st=""
st=st+a[0]
for i in range(1,len(a)):
    diff=ord(a[i]) - ord(st[-1])
    st=st+str(diff)+a[1]
print(st)