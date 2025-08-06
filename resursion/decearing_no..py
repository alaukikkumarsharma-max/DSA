def decearing(n):
    if n==0:
        return
    print(n)
    decearing(n-1)

a=int(input())
result = decearing(a)
