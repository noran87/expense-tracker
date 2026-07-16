
import database as db


def print_menu():
    print("\n Expense Tracker")
    print("1. Add Expense\
          \n2. View Expenses\
          \n3. Show Total Spending\
          \n4. Edit Expense\
          \n5. Delete Expense\
          \n6. Spending by Category\
          \n7. Exit")

             
def main():
    while True: 
        print_menu() 
        
        choice = input("\nChoose an option: ")

        if choice == '1':
            category = input("Category: ").strip()
            if category == "":
                print("Category cannot be empty.")
                continue
        
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue
            
            db.add_expense(category, amount)    
            
            print("\nExpense added successfully!")
            print(f"Category: {category}")
            print(f"Amount: ${amount:.2f}") 
    
        elif choice == '2':
            expenses = db.get_expenses()
            
            print()
            for expense in expenses:
                print(f"ID:{expense[0]}, Category: {expense[1]}, Amount: {expense[2]:.2f}")
               
        elif choice == '3':
            total = db.get_total()
            print(f"Total spending: ${total:.2f}")
        
        
        elif choice == '4':
            
            try:
                expense_id = int(input("Enter expense ID: "))
            except ValueError:
                print("Invalid ID. Please enter a whole number.")
                continue
            
            expense = db.get_expense_by_id(expense_id)
            
            if expense is None:
                print("Expense not found.")
                continue
            
            current_category = expense[1]
            current_amount = expense[2]
            
            print(f'\nCurrent category = {current_category}') 
            print(f'Current amount = ${current_amount:.2f}')
            
            new_category = input("\nEnter new category (or press Enter to keep the current one):").strip()
                        
            if new_category == "":
                new_category = current_category
            
            
            new_amount_input = input("Enter new amount (or press Enter to keep the current one):").strip()
            
            if new_amount_input == "":
                new_amount_input = current_amount
                
            try:
                new_amount = float(new_amount_input)
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue
            
            if new_amount < 0:
                print("Amount cannot be negative.")
                continue
            
            db.edit_expense(expense_id, new_category, new_amount)
            
            print("\nExpense edited successfully!")
            print(f"Category: {new_category}")
            print(f"Amount: ${new_amount:.2f}") 
            
        
        elif choice == "5":
            try:
                expense_id = int(input("\nEnter expense ID for the expense that would you like to delete: "))
            except ValueError:
                print("Invalid ID. Please enter a whole number.")
                continue
            
            confirmation = input("Are you sure? (y/n):").strip().lower()
            
            if confirmation == 'y':
                deleted = db.delete_expense(expense_id)
                print(deleted)
                if deleted == 1:
                    print("\nDeleted successfully!")
                else:
                    print("\nExpense not found.")
                
            elif confirmation == 'n':
                print("Deletion canceled.")

            else:
                print("Invalid Answer. Enter y or n.")  
         
        elif choice == "6":
            spending_by_category = db.get_spending_by_category()
            for category in spending_by_category:
                print(f'category: {category[0]}, total_amount: ${category[1]:.2f}')
                
        elif choice == "7":
            print("Goodbye!")
            break
    
        else: 
            print("Invalid option.")
            
            
if __name__ == "__main__":
    main()      


 
    
    