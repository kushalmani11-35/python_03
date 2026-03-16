a="push maadi kushi padi".split()
ot={}
for i in a:
    if(len(i)%2==0):
        ot[i]=i[0]+i[-1]
    else:
        mid=len(i)//2
        ot[i]=i[mid]
print(ot)            