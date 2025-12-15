n=5
for i in range(n):
    #print space
    print(" "*(n-i-1),end=" ")
    
    #print assending numbers
    for k in range(1,i+2):
        print(k,end=" ")
        
    #print decending order
    for l in range(i,0,-1):
        print(l,end=" ")
    
    #move to the next line
    print()            