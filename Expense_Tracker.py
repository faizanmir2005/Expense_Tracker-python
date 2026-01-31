# start
box=[]

while True:
    # show main menu
        menu= {
        1: "add_expense",
        2: "View Expense ",
        3: "View Summary",
        4: "Exit"
    }
    # take user input from menu
        user=int(input("enter a option:"))
        # loop for show if a choose a key which is not in menu
        if user not in menu:
            print("invalid")
            continue
        # checking user in put and creat a new option called add_expense which includes(date/amount/category/Description) but in loop
        if user == 1:
            
            add_expense={
            "t":input("enter a Date:"),
            "a":input("enter a Amount:"),
            "c":input("enter a Category:"),
            "d":input("Description:")
        }
            print(add_expense)
            box.append(add_expense)

        if user == 2:
             if not box:
                  print("No expenses")
             else:
                  print(box)
        if user == 3:
             if not box:
                  print("No Expenses to summarize")
             else:
                totat=0
                for expense in box:
                     totat+=int(expense["a"])
                     print("Total expense:",totat)
        if user == 4:
             break
             
            
