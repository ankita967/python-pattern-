rows=5
for i in range(rows-1,0,-1):
    print(" "*(rows-i)+"*"+" "*(2*i-3)+("*" if i>1 else" "))