a=input()
b=input()
if len(a) != len(b):
    print("False")
else:
    count = 0
    for i in a:
        if i in b:
            count = count + 1
    if count == len(a):
        print("True")
    else:
        print("False")

