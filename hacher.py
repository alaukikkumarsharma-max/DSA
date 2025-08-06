# print(ord("a"))
# print(ord("z"))
# print(ord("A"))
# print(ord("Z"))
# s="SOSSPSSQSSOR"
# c=s.count("SOS")
# a=len(s)//3
# print(a-c)
# s="SOSOSOSOSDSDSKWOSDOSDOASDOASDFAFJDFDOSOSOWNSOSOSNDSKDDOSOSOSJDSDSOOSOSDSDOSASSOASDSAOSOSODSDSOASDWS"
# print(len(s))
# print(s[0:2])
# s="dkdnlncdsvnsds"
# del s[]
def palindromeIndex(s):
    count = 0
    s = list(s)
    for i in range(0, len(s) // 2):
        a = len(s) - 1 - i
        if s[i] != s[a]:
            if s[i + 1] == s[a]:
                if s[i+2]==s[a-1]:
                    return s.index(s[i])
            elif s[i] == s[a - 1]:
                if s[i+1]==s[a-2]:
                    return s.index(s[a])
        else:
            count=count+1
    if count==len(s)//2:
        return -1

q = int(input().strip())
for q_itr in range(q):
    s = input()
    result = palindromeIndex(s)
    print(result)
