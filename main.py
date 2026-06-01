print("half pyramid pattern of stars (*) is as follows:")
n=int(input("enter a number: "))
for i in range(n):
    for j in range(i+1):
        print("* ",end="")
    print( )