import datetime
name=input("what is your name?")
age=int(input("how old you are?"))
print("Hello",name)
a = datetime.datetime.now()
Year = a.year
b= 100 - age
c= int(Year)+b
print("you will be 100 year old in the year",c)
