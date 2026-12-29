def pattern():
    n=int(input())
    for i in range(0,n):
        for j in range(0,n):
            if i==j:
                print("#",end=" ")
            elif i+j==n-1 :
                print("#",end=" ")
            elif (i==0 or i==n-1 or j==0 or j==n-1):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
                      
# pattern()
def square_pattern():
    n=int(input())
    for i in range(n):
        for j in range(n):
            if i==0 or j==0 or i==n-1 or j==n-1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
# square_pattern()

# function 
''' par with return type 
par without return type
return type with par
return type without par
'''
def sum2number(a,b):
    return (a+b)
result=sum2number(3,4)
# print(result)

def neon():
    n=int(input())
    temp=n
    s=n**2
    total=0
    while s>0:
        r=s%10
        s=s//10
        total+=r
    if temp==total:
        print("yes")
    else:
        print("no")
# neon()

# muliple par not fixed parameter
def sum1(*arss):
    result=sum(arss)
    print(arss)
    print(result)
# sum1(10,12,45,67)  

def duplicate(*args):
    list1=list(args)
    list2=[]
    for i in list1:
        if i in list2:
            print(i)
        else:
            list2.append(i)
# duplicate(12,34,56,78,90,34,56)

def duplicate1(*args):
    for i in range(0,len(args)):
        for j in range(i+1,len(args)):
            if args[i]==args[j]:
                print(args[i])
# duplicate1(10,67,45,45,89,34,89)

def triangle ():
    n=int(input())
    for i in range(0,n):
        for j in range(0,n):
            
            if i==n-1 or j==0:
                print("*",end=" ")
            elif i==j:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
# triangle()

    
    
    

    
            
    

        
    