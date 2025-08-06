def surfaceArea(A):
    for i in A:
        i.append(0)
        i.insert(0,0)
    mylist=[]
    for i in range(len(A)+2):
        mylist.append(0)
    A.insert(0,mylist)
    A.append(mylist)
    con = 0
    for i in range(len(A)):
        for j in range(len(A[i])):
            if i == 0 and j == 0:
                con = 2 * A[i][j] + 2 + con
                if A[i][j + 1] < A[i][j]:
                    con = con + A[i][j] - A[i][j + 1]
                if A[i + 1][j] < A[i][j]:
                    con = con + A[i][j] - A[i + 1][j]

            elif i == 0 and j == len(A[i]) - 1:
                con = 2 * A[i][j] + 2 + con
                if A[i][j - 1] < A[i][j]:
                    con = con + A[i][j] - A[i][j - 1]
                    print(con)
                if A[i + 1][j] < A[i][j]:
                    con = con + A[i][j] - A[i + 1][j]

            elif i == len(A) - 1 and j == 0:
                con = 2 * A[i][j] + 2 + con
                if A[i - 1][j] < A[i][j]:
                    con = con + A[i][j] - A[i - 1][j]
                if A[i][j + 1] < A[i][j]:
                    con = con + A[i][j] - A[i][j + 1]
            elif i == len(A) - 1 and j == len(A[i]) - 1:
                con = 2 * A[i][j] + 2 + con
                if A[i - 1][j] < A[i][j]:
                    con = con + A[i][j] - A[i - 1][j]
                if A[i][j - 1] < A[i][j]:
                    con = con + A[i][j] - A[i][j - 1]
            elif i == 0:
                con = A[i][j] + 2 + con
                if A[i][j] > A[i][j - 1]:
                    con = A[i][j] - A[i][j - 1] + con
                elif A[i][j] > A[i][j + 1]:
                    con = A[i][j] - A[i][j + 1] + con
                elif A[i][j] > A[i + 1][j]:
                    con = A[i][j] - A[i + 1][j] + con
            elif j == 0:
                con = A[i][j] + 2 + con
                if A[i][j] > A[i - 1][j]:
                    con = A[i][j] - A[i - 1][j] + con
                elif A[i][j] > A[i + 1][j]:
                    con = A[i][j] - A[i + 1][j] + con
                elif A[i][j] > A[i][j + 1]:
                    con = A[i][j] - A[i][j + 1] + con

            elif i == len(A) - 1:
                con = A[i][j] + 2 + con
                if A[i][j] > A[i][j - 1]:
                    con = A[i][j] - A[i][j - 1] + con
                elif A[i][j] > A[i][j + 1]:
                    con = A[i][j] - A[i][j + 1] + con
                elif A[i][j] > A[i - 1][j]:
                    con = A[i][j] - A[i - 1][j] + con
            elif j == len(A[i]) - 1:
                con = A[i][j] + 2 + con
                if A[i][j] > A[i - 1][j]:
                    con = A[i][j] - A[i - 1][j] + con
                elif A[i][j] > A[i + 1][j]:
                    con = A[i][j] - A[i + 1][j] + con
                elif A[i][j] > A[i][j - 1]:
                    con = A[i][j] - A[i][j - 1] + con
            else:
                con = 2 + con
                if A[i][j] > A[i - 1][j]:
                    con = A[i][j] - A[i - 1][j] + con
                elif A[i][j] > A[i + 1][j]:
                    con = A[i][j] - A[i + 1][j] + con
                elif A[i][j] > A[i][j - 1]:
                    con = A[i][j] - A[i][j - 1] + con
                elif A[i][j] > A[i][j + 1]:
                    con = A[i][j] - A[i][j + 1] + con
    return con

first_multiple_input = input().rstrip().split()
H = int(first_multiple_input[0])
W = int(first_multiple_input[1])
A = []
for _ in range(H):
    A.append(list(map(int, input().rstrip().split())))
print(A)
result = surfaceArea(A)
print(result)
