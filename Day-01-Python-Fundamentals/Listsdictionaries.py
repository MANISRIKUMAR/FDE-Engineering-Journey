
#A list stores multiple values or diffrent values
customers=["mani","rahul","kilash"]
print(customers[-2])
#---------------------------------
#A dictionary stores information as key-value pairs:
customers={
    "id":101,
    "name":"mani sri  kumar",
    "email":"mani@2005",
    "is_active":True
}
print(customers["id"])

#A list of dictionaries can represent multiple customers:
customers=[
    {"id":101,"name":"mani"},
    {"id":202,"name":"sri"},
    {"id":303,"name":"kumar"}

]
for customer in customers:
    print(customer["name"])