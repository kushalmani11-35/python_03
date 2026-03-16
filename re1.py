def fun(n,i=0):
    if len(n)<=i:
        return " "
    return n[i]+" "+fun(n,i+1)
print(fun("kushal"))