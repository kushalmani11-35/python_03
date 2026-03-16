
def calc():
    a="a"
    b="s"
    c="d"
    d="m"
    v="e"
    print("a=add")
    print("b=sub")
    print("c=div")
    print("d=mul")
    print("v=end")
    while(True):
        h=input("enter the choice")
        if(h==v):
            return"thank you"
        elif(h==a):
            i=int(input("enter the num"))
            j=int(input("enter the num"))
            print(i+j)
        elif(h==b):
            i=int(input("enter the num"))
            j=int(input("enter the num"))
            print(i-j)
        elif(h==c):
            i=int(input("enter the num"))
            j=int(input("enter the num"))
            print(i/j)
        elif(h==d):
            i=int(input("enter the num"))
            j=int(input("enter the num"))
            print(i*j)
        
print(calc())            
