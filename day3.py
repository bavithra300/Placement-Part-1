
def fruitseller():
    cost_price_dozen_mango=float(input())
    price_for_1_mango=int(input())
    sp=12*price_for_1_mango
    cost=sp-cost_price_dozen_mango
    if cost >0:
        print(f"profit{cost:.2f}")
    elif cost==0:
        print("no porfit no loss")
    else:
        print(f"loss : {abs(cost):.2f}")
       
#fruitseller()

def  age():
    birth=int(input())
    current_year=int(input())
    if birth >current_year:
        print((100-birth)+current_year)
    else:
        print(current_year-birth)  
#age()

def switch():
    day=2
    match day:
        case 1:
            print("sunday")
        case 2 :
            print("monday")
        case 3 :
            print("tuesday")
        case 4 :
            print("wednesday")
        case 5:
            print("thurday")
        case 6 :
            print("friday")
        case _ :
            prin("sat")
#switch ()

