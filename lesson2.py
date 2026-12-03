#Task1 ---------------------------------
n= int(input("Enter number: "))
if n>0:
    print("positive")
elif n<0:
    print("Negative")
else:
    print("Zero")

#Task2 ----------------------------
marks = int(input("Enter marks: "))
if marks>=90 and marks<=100:
    print("A")
elif marks>=75 and marks<=89:
    print("B")
elif marks>=50 and marks<=74:
    print("C")
elif marks>=0 and marks<=49:
    print("Fail")
else:
    print("Invalid marks")
