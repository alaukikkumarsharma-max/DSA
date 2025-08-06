def allindicesinarray(s):
    if len(s)==0:
        return [""]
    small=allindicesinarray(s[1:len(s)])
    r=[""]*(2*len(small))
    k=0
    for i in range(len(small)):
        r[k]=small[i]
        k=k+1
    for i in range(len(small)):
        r[k]=s[0]+small[i]
        k=k+1
    return r
s=input()
result=allindicesinarray(s)
print(result)