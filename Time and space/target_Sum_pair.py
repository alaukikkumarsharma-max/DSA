arr=list(map(int,input().split()))
target=int(input())
arr.sort()
i=0
j=len(arr)-1
while i<j:
    if (arr[i]+arr[j])<target:
        i+=1
    elif (arr[i]+arr[j])>target:
        j-=1
    else:
        print(arr[i],arr[j])
        i+=1
        j-=1

