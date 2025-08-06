def toh(n,t1,t2,t3):
    if n==0:
        return
    toh(n-1,t1,t3,t2)
    print(n,"[",t1,"->",t2,"]")
    toh(n-1,t3,t2,t1)

n=int(input())
A=int(input())
B=int(input())
C=int(input())
ressult=toh(n,A,B,C)