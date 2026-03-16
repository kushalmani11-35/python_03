'''#lower secondar triangle
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i+j>n+1):
            print("*",end=" ")
        else:
            print(" ",end=" ") 
    print()       '''
#lower secondar triangle with diaganal
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i+j>=n+1):
            print("*",end=" ")
        else:
            print(" ",end=" ") 
    print()   
