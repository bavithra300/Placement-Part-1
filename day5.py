
def array2D():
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
    
    # transpose
    for i in range(column):
        for j in range(row):
             print(list[j][i],end=" ")
        print()
    
# array2D()
# mongo tree 2D
def mango_tree_row ():
    r=int(input())
    c=int(input())
    tree=int(input())
    list=[]
    temp1=1
    for i in range (r):
        
        r1=[]
        for j in range(c):
            r1.append(temp1)
            temp1+=1
        list.append(r1)   
    print(list)
    if tree in list[0] or tree in list[2]:
        print ("mango tree")
    else:
        print("not mango tree")
    
# mango_tree_row()

# number=list(map(int,input().split()))
# print(number)

def mango_tree_col ():
    r=int(input())
    c=int(input())
    tree=int(input())
    list=[]
    temp1=1
    for i in range (r):
        temp2=temp1
        r1=[]
        for j in range(c):
            r1.append(temp2)
            temp2+=r
        list.append(r1) 
        temp1+=1  
    print(list)
    if tree in list[0] or tree in list[2]:
        print ("mango tree")
    else:
        print("not mango tree")
    
# mango_tree_col()


# addition and subraction for 2D
def addtion_2d():
    
    r1=int(input("enter 1st matrix row"))
    c1=int(input("enter 1st matrix col"))
    list1=[]
  
    for i in range(r1):
        r11=[]
        for j in range(c1):
            r11.append(int(input()))
        list1.append(r11)
    print(list1)
    r2=int(input("enter 2nd matrix row"))
    c2=int(input("enter 2nd matrix col"))
    list2=[]
    for i in range(r2):
        r22=[]
        for j in range(c2):
            r22.append(int(input()))
        list2.append(r22)
    print(list2)
    
    addtion=[]
    for i in range (len(list1)):
        a1=[]
        for j in range(len(list1[i])):
            a1.append(list1[i][j]+list2[i][j])
        addtion.append(a1)
    print(addtion)
        
    
# addtion_2d()
    
def subtraction_2d():
    
    r1=int(input("enter 1st matrix row"))
    c1=int(input("enter 1st matrix col"))
    list1=[]
  
    for i in range(r1):
        r11=[]
        for j in range(c1):
            r11.append(int(input()))
        list1.append(r11)
    print(list1)
    r2=int(input("enter 2nd matrix row"))
    c2=int(input("enter 2nd matrix col"))
    list2=[]
    for i in range(r2):
        r22=[]
        for j in range(c2):
            r22.append(int(input()))
        list2.append(r22)
    print(list2)
    
    subtraction=[]
    for i in range (len(list1)):
        a1=[]
        for j in range(len(list1[i])):
            a1.append(list1[i][j]-list2[i][j])
        subtraction.append(a1)
    print(subtraction)
        
    
# subtraction_2d()

