def solve(N):
    x = 0
    y = N
    mylist = []
    count = 0
    while x < y:
        if x + y == N and x + y == 2 * (x ^ y):
            mylist.append([x, y])
            count += 1
        elif x + y < N:
            x += 1
        else:
            y -= 1
    if count == 0:
        mylist.append([-1, -1])
    return mylist


N = int(input())
out_ = solve(N)
for i_out_ in out_:
    print(' '.join(map(str, i_out_)))