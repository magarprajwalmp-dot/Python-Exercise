n=int(input("Enter a value: "))
d=0
while n!=0:
    c=n%10
    d=d*10+c
    n=n//10
    print("The reverse of the number is:", d)