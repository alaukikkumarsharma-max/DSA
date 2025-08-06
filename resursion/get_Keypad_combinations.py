keypad=["?!","abc","def","ghi","jkl","mnop","qrst","uv","wxyz","./"]
s=input()
def getKeypadcombination(s):
    if len(s)==0:
        return [""]
    small=getKeypadcombination(s[1:len(s)])
    myres=[]
    ch=s[:1]
    idx=int(ch)
    for word in keypad[idx]:
        for ele in small:
            myres.append(word+ele)
    return myres
result=getKeypadcombination(s)
print(result)