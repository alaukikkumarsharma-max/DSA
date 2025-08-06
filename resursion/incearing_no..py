def decearing(n):
    if n==0:
        return
    decearing(n-1)
    print(n)
a=int(input())
result=decearing(a)