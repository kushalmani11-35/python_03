'''n=int(input("e the num"))
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==i):
            print(i,end=" ")
        else:
            print(" ",end=" ")
    print()'''  
'''
n=5
for i in range(n+1,0,-1):
    for j in range(n*2-1,0,-1):
        if(i+j==n+1 or i==n or j-i==n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''
