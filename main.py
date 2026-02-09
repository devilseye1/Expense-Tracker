import sqlite3
from datetime import datetime

class ExpenseTracker:
    def __init__(self, db_name="expenses.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    # Creating Table

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            amount REAL,
                            category TEXT,
                            description TEXT,
                            date TEXT
                            )
        """)

        self.conn.commit()


    # Adding Expenses...

    def add_expense(self):
        amount = float(input("Enter Amount: "))
        category = input("Enter Category: ")
        description = input("Enter Description of your expense: ")
        date = datetime.now().strftime("%Y-%m-%d")
        self.cursor.execute("""
        INSERT INTO expenses (amount, category, description, date)
                            VALUES(?, ?, ?, ?)""", (amount, category, description, date))
        
        self.conn.commit()
        print("Successfully added your expenses! \n")

    
    # Viewing All Expenses...

    def view_expense(self):
        self.cursor.execute("SELECT * FROM expenses")
        rows = self.cursor.fetchall()

        print("\nID | Amount | Category | Description | Date")
        print("-"*50)

        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
        print()


    # Filtering Data by Category

    def filter_by_category(self):
        category = input("Enter category: ")

        self.cursor.execute("""
        SELECT * FROM expenses WHERE category = ?""", (category,))

        rows = self.cursor.fetchall()

        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
        print()


    # Delete Expenses...
    def delete_expense(self):
        expense_id = int(input("Enter Expense ID to delete: "))
        self.cursor.execute("""
        DELETE FROM expenses WHERE id = ?
    """,(expense_id,))
        
        self.conn.commit()
        print("Expense Deleted Successfully! \n")

    

    # Showing Monthly Summary of Expenses...

    def monthly_summary(self):
        month = input("Enter Month (MM-YYYY): ")
        self.cursor.execute("""SELECT SUM(amount) FROM expenses
                            WHERE date LIKE ?
                            """, (month + "%",))
        
        total = self.cursor.fetchone()[0]

        if total:
            print(f"Total expenses for {month}: Rs {total}\n")
        else:
            print("No expenses found. \n")


# Creating Menu System to do all the operations...

def main():
    tracker = ExpenseTracker()

    while True:
        print("""===== Expense Tracker =====""")
        print("""
              1. Add Expense
              2. View Expenses
              3. Filter by Category
              4. Delete Expense
              5. Monthly Summary
              6. Exit
              """)
        
        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.add_expense()

        elif choice == "2":
            tracker.view_expense()

        elif choice == "3":
            tracker.filter_by_category()

        elif choice == "4":
            tracker.delete_expense()

        elif choice == "5":
            tracker.monthly_summary()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid Choice \n")

if __name__ == "__main__":
    main()