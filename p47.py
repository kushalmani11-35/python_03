n=input("enter the string")
i=0
s=""
while(i<len(n)):
    if(n[i]in "aeiouAEIOU"):
        s+=n[i]   
    i+=1
print(s)    