n=int(input("enter the num"))
for i in range(1,n+1):
    k=chr(65)
    for j in range(1,n+1):
        if(i<=j):
            print(k,end=" ")
            k=chr(ord(k)+1)
        else:
            print(" ",end=" ")
    print()            