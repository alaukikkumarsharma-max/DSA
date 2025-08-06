def sol(arr):
    if arr is False:
        print(0)
        return
    if arr.count(arr[0]) == len(arr):
        if len(arr) % 2 == 0:
            ans = len(arr) // 2
            print(ans)
            return
        else:
            ans = (len(arr) // 2) + 1
            print(ans)
            return

    hsmp = {}
    for i in arr:
        if i not in hsmp:
            hsmp[i] = arr.count(i)

    mylist = list(hsmp.values())
    if mylist.count(mylist[0]) == len(mylist):
        print(max(mylist))
        return
    else:
        ans=max(mylist)
        if mylist.count(ans)>1:
            print(ans)
            return
        if ans>2:
            if ans % 2 == 0:
                print(ans // 2)
                return
            else:
                print((ans // 2) + 1)
                return
        else:
            print(ans)
            return


t = int(input())
for i in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    sol(arr)