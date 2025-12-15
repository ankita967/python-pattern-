n=int(input("Enter the size of the pattern= "))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(chr(96+j),end=" ")
    print()    