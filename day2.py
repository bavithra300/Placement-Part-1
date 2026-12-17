def dicount():
  item1=float(input())
  item2=float(input())
  dic=int(input())
  total=item1+item2
  print(total)
  dic_price=(total/100)*10
  print(dic_price)
  rem=total-dic_price
  print(rem)
#dicount()

def midpoint():
    x1=2
    x2=4
    y1=10
    y2=15
    mid1=(x1+y1)/2
    mid2=(x2+y2)/2
    print(mid1,mid2)
#midpoint()

def q1():
  i=int(input())
  b=int(input())
  length=(i*2)+(b*2)
  carpet=i*b
  print("length",length,"m")
  print("carpet",carpet,"sqm")
#q1()

def q2():
  w=int(input())
  x=int(input())
  y=int(input())
  profit=(w*x)-(w*y)-100
  print(profit)
#q2()

def q3():
  total=int(input())
  team_count=int(input())
  team_size=total//team_count
  left_out=total%team_count
  print(f"team_size {team_size}")
  print(f"left_out {left_out}")
# q3()
    


