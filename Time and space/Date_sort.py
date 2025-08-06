def datesort(arr):
    count_sort(arr, 1000000, 100, 32)
    count_sort(arr, 10000, 100, 12)
    count_sort(arr, 1, 1000, 2501)
    return arr
def count_sort(arr,div,mod,size):
    farr = []
    for i in range(size):
        farr.append(0)
    for i in range(len(arr)):
        farr[(arr[i]//div) % mod] = farr[(arr[i]//div) % mod] + 1
    for i in range(1, len(farr)):
        farr[i] = farr[i] + farr[i - 1]
    ans = []
    for i in range(len(arr)):
        ans.append(0)
    for i in range(len(arr) - 1, -1, -1):
        pos = farr[(arr[i]//div) % mod] - 1
        ans[pos] = arr[i]
        farr[(arr[i]//div) % mod] -= 1
    for i in range(len(ans)):
        arr[i] = ans[i]
arr = list(map(int, input().split()))
result = datesort(arr)
print(result)
