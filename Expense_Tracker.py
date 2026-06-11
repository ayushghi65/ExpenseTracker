from datetime import date
class  ExpenseTracker:
    def __init__(self):
        self.expense=[]
        try:
            with open("expense.csv","r") as file:
                for line in file:
                    line=line.strip()
                    if line:
                        parts=line.split(",")
                        expense={
                            "date":parts[0],
                            "description":parts[1],
                            "amount":float(parts[2]),
                            "category":parts[3]
                        }
                        self.expense.append(expense)
        except:
            pass
    def add_expense(self,description,amount,category):
        today=str(date.today())
        expense={
            "date":today,
            "description":description,
            "amount":str(amount),
            "category":category
        }
        self.expense.append(expense)
        with open("expense.csv","a") as file:
           file.write(today + "," + description + "," + str(amount) + "," + category + "\n")
    def view_all_expense(self):
        if len(self.expense)==0:
            print("You haven't added your expenditure yet!!")
        else:
            for date in self.expense:
                print(date["date"],"-",date["description"],"-",date["amount"],"-",date["category"],"\n")
    def total_spent(self):
        total=0
        for  amount in self.expense:
            total+=amount["amount"]
        print("Your total expenditure is:",total)
    def spent_by_category(self):
        categories = {}
        for exp in self.expense:
            cat = exp["category"].upper()
            if cat in categories:
                categories[cat] += float(exp["amount"])
            else:
                categories[cat] = float(exp["amount"])
        
        print("Expenses by category:")
        for cat, amount in categories.items():
            print(f"{cat}: {amount}")
tracker=ExpenseTracker()
while True:
    ch=int(input("1.Add expense\n2.View all expense\n3.Total spent\n4.Spent by category\n5.Exit\n"))
    if ch==1:
        description=input("Enter description: ")
        amount=float(input("Enter amount: "))
        category=input("Enter category: ")
        tracker.add_expense(description,amount,category)
    elif ch==2:
        tracker.view_all_expense()
    elif ch==3:
        tracker.total_spent()
    elif ch==4:
        tracker.spent_by_category()
    elif ch==5:
        exit(0)
    else:
        print("Make a valid choice!!")

