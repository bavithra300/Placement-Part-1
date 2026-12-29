
class Form:
    name=""
    roll_no=0
    def football(self):
        print("football")
s1=Form()
s2=Form()
s1.name="bavi"
s2.name="yuva"
# s1.football()
# print(s1.name)
# print(s2.name)

class details():
    name=""
    dep=""
    rollno=0
    marks=0
    def details1(self):
        print(self.name)
        print(self.dep)
        print(self.marks)
s1=details()
s2=details()
students=[s1,s2]
# for i in range(2):
#     students[i].name=input("name")
#     students[i].dep=input("dep:")
#     students[i].rollno=int(input("rollno:"))
#     students[i].marks=int(input("marks:"))
# for i in range(2):
#     students[i].details1()
    
class details:
    def __init__(self,name,dep,mark):
        self.name=name 
        self.dep=dep 
        self.mark=mark
    def display(self):
        print(self.name)
        print(self.dep)
s1=details("bavi","cse",90)
s2=details("yuva","ai",98)
# s1.display()
# s2.display()







    