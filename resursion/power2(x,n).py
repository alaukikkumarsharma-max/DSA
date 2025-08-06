def power(x,n):   #here time complexticity of O(logn) for perfact square
    if n==0:
        return 1
    f1=power(x,n//2)
    xn=f1*f1
    if n%2==1:
        xn=xn*x
    return xn

a=int(input())
b=int(input())
result=power(a,b)
print(result)