def max_row():
    row=int(input())
    column=int(input())
    list=[]
    for i in range(row):
        r=[]
        for j in range(column):
            num=int(input())
            r.append(num)
        list.append(r)
    print(list)
    
    max_list=[]
    for i in range(len(list)):
        r2=[]
        r2.append(max(list[i]))
        max_list.append(r2)
    print(max_list)
    
# max_row()

def rowCol_sum():
    row=int(input())
    column=int(input())
    list=[]
    for i in range(row):
        r=[]
        for j in range(column):
            num=int(input())
            r.append(num)
        list.append(r)
    print(list)
    
    output_list=[]
    for i in range(len(list)):
        r2=[]
        r2.append(sum(list[i]))
        output_list.append(r2)
        
    for i in range(column):
        r1=[]
        total=0
        for j in range(row):
            total+=list[j][i]
        r1.append(total)
        output_list.append(r1)
    print(output_list)
# rowCol_sum()

# different column in each row 
def n_colum():
    r=int(input("enter the row"))
    m=[]
    for i in range(r):
        c=int(input("enter the col"))
        l=[]
        for j in range(c):
            l.append(int(input()))
        m.append(l)
        
    for i in range(r):
        for j in range(len(m[i])):
            print(m[i][j])
        print()
    print(m)
        
# n_colum()

# string
def reverse():
    s=input()
    rev_s=""
    for i in range(len(s)-1,-1,-1):
        rev_s+=s[i]
        
    print(s)
    print(rev_s)   
# reverse()
# reverse using sling
def reverse():
    s=input()   
    print(s)
    print(s[::-1])   
# reverse()

# check the string is present or not 
def string():
    string="python is one of easiests programming language"
    if "python" in string:
        print("yes")
    else:
        print("no")
# string()

def vowels():
    string= input()
    list11=list(string.split())
    length=len(string)
    list1=[]
    for i in list11:
        count=0
        for j in i:
            if j in "aeiou":
                count+=1
        list1.append(count)
    print("length of string : ",length)
    print("vowel count : ",list1)
# vowels()

# without bulid in function
def vowels():
    string = input()
    list11=[]
    r=""
    for i in string:
        if i!=" ":
            r+=i
        else:
            list11.append(r)
            r=""
    list11.append(r)
    length=0
    for i in string :
        length+=1

    print(list11)
    list1=[]
    for i in list11:
        count=0
        for j in i:
            if j=='a' or j=='e' or j=='i' or j=='o' or j=='u':
            # if j in "aeiou":
                count+=1
        list1.append(count)
    print("length of string : ",length)
    print("vowel count : ",list1)
vowels()

# ord return number and chr return char
# print(ord('b'))
# print(chr(98))


        
        
        
            
            



        


    