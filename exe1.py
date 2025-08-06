# while True:
#     try:
#         a = int(input())
#         b = int(input())
#         c=a/b
#         print(c)
#         break
#     except ValueError:
#         print("Please input integers only! Try again")
#     except ZeroDivisionError:
#         print("Please input non-zero denominator")
# s="abcdfjkclcld"
# for i in range(0, len(s) // 2):
#     print((s[-i-1]))
#
import math
import os
import random
import re
import sys

if __name__ == '__main__':
    n = int(input().strip())

    genes = input().rstrip().split()

    health = list(map(int, input().rstrip().split()))

    s = int(input().strip())
    mylist = []
    for s_itr in range(s):
        first_multiple_input = input().rstrip().split()

        first = int(first_multiple_input[0])

        last = int(first_multiple_input[1])

        d = first_multiple_input[2]
        m1=[]
        m2=[]
        for i in range(first, last + 1):
            print(i)
            m1.append(genes[i])
            m2.append(health[i])
        count = 0
        a=2
        for j in range(len(d)):
            if d[j] in m1:
                a=m1.count(d[j])
                print(d[j])

            elif d[j:j+a] in dict_items.values():
                print(d[j:j+a])
                a=a+1

        # mylist.append(count)
        # print(mylist)
        # print(min(mylist))
        # print(max(mylist))
