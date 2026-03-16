'''n=int(input("e the num:"))
for i in range(1,n+1):
    for j in range(1,n*2):
        if(j>=n-i+1 and j<=n+i-1 ):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''
n=5
for i in range(n+1,0,-1):
    for j in range(n*2-1,0,-1):
        if(j>n-i+1 and j<n+i-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() 
          