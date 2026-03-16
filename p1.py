a= input("enter the string")
s=''
for i in a:
    s=i
    if("a"<=s<="z"):
        if(ord(s)%2==0):
            print(s)