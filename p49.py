str=input("enter the string")
s=""
i=0
while(i<len(str)):
    if "A"<=str[i]<="Z":
        s+=chr(ord(str[i])+32)
    elif("a"<=str[i]<="z"):
        s+=chr(ord(str[i])-32)
    else:
        s+=str[i]
    i+=1
print(s)                