n,m,k=map(int,input().split())
a=list(map(int,input().split()))
a=a.sort()
b=(n//2)
median=a[b]
check=a[k-2]
count=0
while check<median:
	check=check+1
	count+=1
print(count)
