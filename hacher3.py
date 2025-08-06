def anagram(s):
    if len(s)%2==0:
        count=0
        a=list(s[len(s)//2:])
        for i in range(len(s)//2):
            if s[i] not in a:
                count=count+1
            else:
                a.remove(s[i])
        return count
    else:
        return -1

q = int(input().strip())
for q_itr in range(q):
    s = input()
    result = anagram(s)
    print(result)