#Expence traker

expenseslist=[] #List Of expenses in form of dictionarty
print("Welcome to Expene Tracker:")

while True:
    print("===MENU===")
    print("1.Add Expense:")
    print("2.View All Expense:")
    print("3.View Total Kharcha:")
    print("4.Exit")

    choice=int(input("Please Enter Your Choice"))
#1. add expenses
    if(choice==1):
        date=input("Enter A Date")
        category=input("Enter The Category?(food,travel,shoping,books)")
        description=input("Enter a description:")
        amount=float(input("Enter The Amount:"))
        
        expence={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expenseslist.append(expence)
        print("\nExpenses Is added succesfully")

#2.view All Expenses
    elif(choice==2):
        if(len(expenseslist)==0):
            print("NO Expenses Added. ")
        else: 
            print("====all expenses====")
            count=1
            for eachkharcha in expenseslist:
                print(count,eachkharcha["date"],eachkharcha["category"],eachkharcha["description"],eachkharcha["amount"])
                count=count+1
#3.view Total spending
    elif(choice==3):
        total=0
        for eachkharcha in expenseslist:
            total=total+eachkharcha["amount"]
        print("Total Kharcha:",total)
#4.exit
    elif(choice==4):
        print("Thank You Using my application")
        break

    else:
        print("Invalid Choice Try again:")

         
    

