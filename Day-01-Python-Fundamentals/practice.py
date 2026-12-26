#ex:1
custoID=23
custname="mani"
email="jallellamanisrikumar@gmail.com"
accbal=50000
isActive=True
print("customer id:",custoID)
print("email:",email)
print("account balance",accbal)
if isActive==True:
    print("he is active"," ")
#--------------------------------------------
def get_priority(amount):
    # Your logic here
    if amount>10000:
        print("high")
    elif amount>5000:
        print("medium")
    else:
        print("low")
get_priority(1)
# ex-3--------------------------------------------------
customers = [
    {"id": 1, "name": "Mani"},
    {"id": 2, "name": "Rahul"},
    {"id": 3, "name": "Priya"}
]
def find_cust(id):
    for customer in customers:
        if customer["id"]==id:
            return customer
    return None
reult=find_cust(2)
print(reult)
