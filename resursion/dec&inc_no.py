def decearing(n):
    if n==0:
        return
    print(n)
    decearing(n-1)
    print(n)
a=int(input())
result=decearing(a)