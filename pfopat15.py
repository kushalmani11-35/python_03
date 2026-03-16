n=int(input("e the num:"))
for i in range(1,n+1):
    k=65
    for j in range(1,n+1):
        if(i+j<=n+1):
            print(chr(k),end=" ")
            k+=1
        else:
            print(" ",end=" ")
    print()          