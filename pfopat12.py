n= int(input("enter the number"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("*",end=" ")
        elif(i==n//2+1 or j==n//2+1):
            print("*",end=" ")
        elif(i+j==n+1 or i==j):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()                    