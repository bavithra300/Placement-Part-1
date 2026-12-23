
# we use axis value for validation if i>='A' and i<='Z' and
# store the valid option in one string and check whwther the current element in the string
def password():
    s=input()
    upper=lower=digit=special=False
    for i in s:
        if i.isupper():
            upper=True
        elif i.islower():
            lower=True
        elif i.isdigit():
            digit=True
        elif  not i.isalnum():
            special=True
        
    if not upper:
        print("invalid password password must contain atleast one upper case")
    if not lower:
        print("invalid password password must contain atleast one  lower case")
    if not digit:
        print("invalid password password must contain atleast one digit")
    if not special:
         print("invalid password password contain atleast one special char")
    if upper and lower and digit and special:
        print("valid password")
        
# password()

# dictionary
def dictionary():
    st1={
        "name":"bavithra",
        "age":19,   
    }
    print(st1)
    print(st1["name"])
    st1["name"]="bavi"
    st1.update({"age":20})
    st1["father"]="sudhakar"
    print(st1)
# dictionary()

# get the input from the user
def dictionary():
    dic1={}
    t=int(input())
    for i in range(t):
        key=input()
        value=input()
        dic1[key]=value
    print(dic1)
# dictionary()

def dic():
    t=int(input("no of st"))
    dic1={}
    for i in range(t):
        r=int(input("st dic count"))
        key1=input()
        value1={}
        for j in range(r):
            key=input("st key")
            value=input("st value")
            value1[key]=value
        dic1[key1]=value1
    print(dic1)
# dic()

# pattern program
def pattern():
    n=int(input())
    for i in range(1,n+1):
        print((" "*(i-1) ) + ('*' * (n-(i-1))))
# pattern()
def pattern():
    n=int(input())
    for i in range(n,0,-1):
        print((" "*(i-1) ) + ('*' * (n-(i-1))))
# pattern()
# def pattern():
#     n =int(input())
#     temp=n//2
#     for i in range(-temp,temp+1):
#         if i<0:
#             i=abs(i)
#         print("*" *(i-n+1))
        
def diamond():
    n=int(input())
    for i in range(n-1):
        for j in range(i,n):
            print(" ",end=' ')
        for k in range(i):
            print("*",end=' ')
        for l in range(i+1):
            print("*",end=" ")
        print()

    for i in range(n):
        for j in range(i+1):
            print(" ",end=' ')
        for k in range(i,n-1):
            print("*",end=' ')
        for l in range(i,n):
            print("*",end=" ")
        print()
    
# diamond()

def Hourglass():
    n=int(input())
    for i in range(n-1):
        for j in range(i+1):
            print(" ",end=" ")
        for k in range(i,n-1):
            print("*",end=" ")
        for l in range(i,n):
            print("*",end=" ")
        print()
    for i in range(n):
        for j in range(i,n):
            print(" ",end=" ")
        for k in range(i):
            print("*",end=" ")
        for l in range(i+1):
            print("*",end=" ")
        print()
# Hourglass()
        
def pattern():
    n=int(input())
    for i in range(n-1):
        for j in range(i+1):
            print(" ",end=" ")
        for k in range(i,n):
            print("*",end=" ")
        print()
    for i in range(n):
        for j in range(i,n):
            print(" ",end=" ")
        for k in range(i+1):
            print("*",end=" ")
        print()
# pattern()

