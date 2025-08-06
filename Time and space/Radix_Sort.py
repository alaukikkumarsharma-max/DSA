def radixSort(arr):
    b = max(arr)
    exp=1
    while exp<=b:
        count_sort(arr,exp)
        exp=exp*10
    return arr
def count_sort(arr,exp):
    farr = []
    for i in range(10):
        farr.append(0)
    for i in range(len(arr)):
        farr[(arr[i]//exp)%10] = farr[(arr[i]//exp)%10] + 1
    for i in range(1, len(farr)):
        farr[i] = farr[i] + farr[i - 1]
    ans = []
    for i in range(len(arr)):
        ans.append(0)
    for i in range(len(arr) - 1, -1, -1):
        pos = farr[(arr[i]//exp)%10] -1
        ans[pos] = arr[i]
        farr[(arr[i]//exp)%10] -= 1
    for i in range(len(ans)):
        arr[i] = ans[i]
arr = list(map(int, input().split()))
result=radixSort(arr)
print(result)
