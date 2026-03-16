'''a=[100,200,50,40,10]
s=[]

for i in a:
    s.append(sum(a)-i)
print(s ) '''
'''sum= 5+0j
print(type(sum))
print("kushal")'''
'''a= int(input("the bill"))
b=input("e the mode of pay")
if b=="cr":
    print("dis 10%")
    print(a-(a*10/100))
elif b=="db":
    print("dis 20%")
    print(a-(a*20/100))
elif b=="upi":
    print("dis 30%")
    print(a-(a*30/100))
else:
    print("cash on de")        '''
'''n=5
k=5
for i in range(0,n+1):
    for j in range(k-i,0,-1):
        print(j,end=" ")
    print()    
       '''
'''a=input("enter the word")
if len(a)>=3:
    if a.endswith("ing"):
        a=a+"ly"
    else:
        a=a+"ing"
print("the result:",a)        '''    
m=[12,"kushal","the",[1,5,4]]
m[2]="x"
print(m)