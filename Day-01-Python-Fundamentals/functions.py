#functions let us resue code and make it more readable
def create_ticket(customername,issue):
     
    print("ticket created")
    print("cutomer:",customername)
    print("ticket issue:",issue)
   
create_ticket("mani","paymentfailed")
create_ticket("msk","loginfailed")
#--------------------------------------------------------------
def cal_prio(amt):
    if amt>10000:
        print("high")
    elif amt>5000:
        print("medium")
    else:
        print("low")

result=cal_prio(90000)
print(result)