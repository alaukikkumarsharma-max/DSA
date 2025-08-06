def pzz(n):
    if n==0:
        return
    print("pre",n)
    pzz(n-1)
    print("in",n)
    pzz(n-1)
    print("post",n)

a=int(input())
result=pzz(a)