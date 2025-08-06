x=input()
stack = []
for i in x:
    if i == "(" or i == "{" or i == "[":
        stack.append(i)
    if i == ")" and stack[-1] == "(":
        stack.pop(-1)
    elif i == "}" and stack[-1] == "{":
        stack.pop(-1)
    elif i == "]" and stack[-1] == "[":
        stack.pop(-1)
if len(stack) == 0:
    print("balanced")
else:
    print("not balanced")
