def strong_no ():
    n=int(input())
    temp=n
    total=0
    while n>0:
        r=n%10
        n=n//10
        factorial=1
        for i in range (1,r+1):
            factorial=factorial*i
        total+=factorial
    if total==temp:
        print("it is strong number")
    else:
        print("it is not a storng number")
# strong_no ()

#automorphic
def q2 ():
    n=int(input())
    square=n**2
    digit=len(str(n))
    last_two_value= square % (10**digit)
    if n == last_two_value:
        print("it is automorphic")
    else:
        print("it is not automorphic")
# q2 ()

# other method for automorphic
# temp=square
# while n>0:
#     if n%10 !=temp%10 :
#         print("not automorphic")
#     n=n//10
#     temp=temp//10
#     else:
#         print("automorphic")

# array
def array ():
    size=int(input())
    list=[]
    for i in range (0,size):
        list.append(int(input()))
    print(list)
    list
    list [0]=100
    list[-1]=134
    print(list)
    t=tuple(list)
    print(t)
    print(list[1:3])
# array ()

def max_of_list():
    list=[12,45,67,34,90,900]
    # max_value=max(list)
    max_value=0
    for i in list:
        if i>max_value:
            max_value=i
    print(max_value)
# max_of_list() 

def prime_number ():
    n=int(input("enter the positive number : "))
    sq_root=int(n**0.5)
    for i in range (2,sq_root+1): 
        if n%i==0:
            print("it is not prime")
            break
    else:
        print("it is prime number")
# prime_number ()

def armstrong_number():
    n=int(input())
    length=len(str(n))
    total=0
    temp=n
    while n>0:
        r=n%10
        total+=r**length
        n=n//10
    if temp==total:
        print("armstrong number")
    else:
        print("it is not a armstrong number")
# armstrong_number ()

# ascending order of list 
def ascending_order ():
    list=[4,1,78,56,34]
    for i in range(len(list)):
        for j in range(len(list)-1):
            if list[j] > list[j+1] :
                list[j],list[j+1]=list[j+1],list[j]
    print(list)
# ascending_order() 



            




        
    

        