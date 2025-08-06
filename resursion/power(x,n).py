def power(x,n):
    if n==0:
        return 1
    else:
        return x * power(x,n-1)

a=int(input())
b=int(input())
result=power(a,b)
print(result)