#Task1 -----------
n= int(input("Enter n: "))
for i in range(1,n+1):
    if i%2==0:
        print(i)

#Task2 --------------
n1 = int(input("Eneter a number: "))
for i in range(1,11):
    print(f"{n1} * {i} = {n1*i}")

#Task3 --------------
n=int(input("Enter an number: "))
sum=0
while n!=0:
    sum=sum+n
    n=int(input("Enter n: "))
print(sum)   
