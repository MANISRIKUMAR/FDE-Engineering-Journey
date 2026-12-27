def calculate_total(price,quantity):
    total=price*quantity
    add=price+quantity
    return total,add
result=calculate_total(10,3)
print(result)

#possitional arguments
def emp(name,sal):
    print(name,sal)
emp("mani",400)
#key word argument
def keyword(name,classs):
    print(name,classs)
keyword(name="mani",classs=3)
#default
def create_ticket(customer,priority="medium"):
    print(customer,priority)
create_ticket("mani")
create_ticket("rahul","high")

#Variable-length arguments
def cal_sum(*numbers):
    total=0
    for number in numbers:
        total+=number
    return total
print(cal_sum(10,20))
a=cal_sum(1,2,3,4,5)
print(a)
#kwargs
def display(**details):
    for key,values in details.items():
        print(key,":",values)
display(
    name="mani",
    classs=30,
    city="nlg"
)