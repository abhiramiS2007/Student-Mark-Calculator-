a=int(input("enter the mark of python"))
b=int(input("enter the mark of chemistry "))
c=int(input("enter the mark of maths"))
totalmark=a+b+c
print("total mark is",totalmark)
avg=a+b+c/3
if avg>=80:
  print("gradea")
elif avg<80and avg>60:
  print("gradeb")
else:
  print("gradec")
