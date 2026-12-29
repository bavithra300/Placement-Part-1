def string():
    s=input()
    number=0
    vowel=0
    cons=0
    for i in s:
        if i in "aeiouAEIOU":
            vowel+=1
        elif i in"0123456789":
            number+=1
        else:
            cons+=1
    print(f"vowel :{vowel} number:{number} constant : {cons}")
# string()

# regression
def fact(num):
    if num==1:
        return 1
    else:
        return num*fact(num-1)
# print(fact(5))
def fabo(num):
    if num==0:
        return 0
    elif num==1:
        return 1
    else:
        return fabo(num-1)+fabo(num-2)
print(fabo(5))
