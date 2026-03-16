a=['jio.com','python.py','file.txt','google.com']
out=[]
dc={}
for i in a:
    b=i.split(".")
    if(b[-1] not in out):
        out.append(b[-1])
print(out)  

