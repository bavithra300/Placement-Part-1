
#fibonacci ( for loop)
def fibonacci():
    num=int(input())
    a=0
    b=1
    for i in range (1,num+1):
        if i==1:
            print(a)
        elif i==2 :
            print(b)
        else:
            a,b=b,a+b
            print(b)
#fibonacci ()   

#sum of digit
def sum_of_digit ():
    num=int(input())
    total=0
    while num>0:
        num1=num%10
        num=num//10
        total+=num1
    print(total)
# sum_of_digit ()

def q1 ():
    num1=int(input())
    num2=int(input())
    sum1=0
    sum2=0
    for i in range (1,num1):
        if num1%i==0:
            sum1+=i
    for i in range (1,num2):
        if num2%i==0:
            sum2+=i
    r1=sum1/num1
    r2=sum2/num2
    # if sum1 * num2 == sum2 * num1:
    if r1==r2 :
        print("friendly pair")
    else:
        print("no pair")
# q1 ()

def q1_optimal ():
    num1=int(input())
    num2=int(input())
    sum1=0
    sum2=0
    for i in range (1,int(num1**0.5)+1 ) :
        if num1%i==0:
            sum1+=i
            if i!= num1//i:
                sum1+=num1//i
    for i in range (1,int(num2**0.5)+1 ) :
        if num2%i==0:
            sum2+=i
            if i!= num2//i:
                sum2+=num2//i
    r1=sum1/num1
    r2=sum2/num2
    if r1==r2 :
        print("friendly pair")
    else:
        print("no pair")
# q1_optimal ()   

def q2 ():
    n=int(input())
    num=4
    for i in range(num):
        print(num)
        num+=(i+1)**2    
# q2 ()

def q3 () :
    no_item=int(input())
    heating_time=float(input())
    if no_item==1:
        print("heating time",heating_time)
    elif no_item ==2:
        heating_time+=heating_time/2
        print("heating time",heating_time)
    elif no_item==3:
        heating_time=2*heating_time
        print("heating time",heating_time)
    else:
        print("more item")
# q3 ()

def q4 ():
    r=int(input())
    c=int(input())
    tree=int(input())
    # if (r<tree<=r*2)|((c-2)*r <tree <=(c-1)*r)
    if (r< tree <=r+r ) | ((r*c)-r-r < tree <= (r*c)-r):
        print("It is a mango tree")
    else:
        print("It is not a mango tree")
# q4()

def q5 ():
    n=int(input())
    temp=n
    rev=0
    while n>0:
        r=n%10
        rev=rev*10+r
        n=n//10
    if rev==temp:
        print("palindrome")
    else:
        print("not palindrome")
# q4 () second row and last cloumn 
def q4 ():
    r=int(input())
    c=int(input())
    tree=int(input())
    # list=[]
    # temp=2
    # for i in range (c+1):
    #     list.append(temp)
    #     temp+=r
        
    if ((c-1)*r <tree <=(c)*r):
        print("It is a mango tree")
    # elif tree in list :
    elif tree % r==2:
   
        print("It is a mango tree")
    else:
        print("It is not a mango tree")
q4()



        
        
        
    
        
    
    