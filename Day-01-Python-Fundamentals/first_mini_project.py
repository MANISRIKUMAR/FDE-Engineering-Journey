#Build a command-line Customer Support Ticket Management System.
tickets = []

def create_ticket(name,issue):
    ticket1={
        "id":len(tickets)+1,
        "name":name,
        "issue":issue,
        "status":"open"
    }
    tickets.append(ticket1)   

def view_tickets():
    if(len(tickets)==0):
        print("no tickets found")
    else:
        for ticket in tickets:
            print("Ticket ID:",ticket["id"])
            print("customer:",ticket["name"])
            print("issue:",ticket["issue"])
            print("status:",ticket["status"])

    

def search_ticket(id):
    for ticket in tickets:
        if ticket["id"]==id:
            print("Ticket ID:",ticket["id"])
            print("customer:",ticket["name"])
            print("issue:",ticket["issue"])
            print("status:",ticket["status"])
            return
            
    else:
            print("ticket not found")

     
 

def update_ticket(id,pro):
    pro=pro.lower().strip()
    for ticket in tickets:
        if ticket["id"]==id:
            print("Ticket ID:",ticket["id"])
            print("customer:",ticket["name"])
            print("issue:",ticket["issue"])
            print("status:",ticket["status"])
            print("after updating the status")
            ticket["status"]=pro
            print("status:",ticket["status"])
            return
    else:
            print("ticket not found")




    

while True:
    print("\nCUSTOMER SUPPORT SYSTEM")
    print("1. Create Ticket")
    print("2. View Tickets")
    print("3. Search Ticket")
    print("4. Update Ticket")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name=input("enter your name : ")
        issue=input("enter your issue: ")
        create_ticket(name,issue)
    elif choice == "2":
        view_tickets()
    elif choice == "3":
        id=int(input("enter the ticket id: "))
        search_ticket(id)
    elif choice == "4":
        allowed_statuses = ["open", "in progress", "resolved"]
        id=int(input("enter the ticket id: "))
        pro=input("enter the new status: ")
        if pro in allowed_statuses:
            update_ticket(id,pro)
        else:
            print("Invalid status. Please choose from the allowed statuses.")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")



