import sqlite3
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL
    )
""")

conn.commit()
print("Database and table are ready!")
def add_expense(amount, category, date):
    cursor.execute(
        "INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
        (amount, category, date)
    )
    conn.commit()
    print(f"Added: {category} - {amount} on {date}")

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    if not rows:
        print("No expenses found yet.")
        return
    print("\nID | Amount | Category | Date")
    print("-" * 35)
    for row in rows:
        print(f"{row[0]}  | {row[1]}   | {row[2]} | {row[3]}")

def category_summary():
    cursor.execute("""
        SELECT category, SUM(amount), AVG(amount)
        FROM expenses
        GROUP BY category
    """)
    rows = cursor.fetchall()
    if not rows:
        print("No expenses to summarize yet.")
        return
    print("\nCategory | Total | Average")
    print("-" * 30)
    for row in rows:
        print(f"{row[0]} | {row[1]:.2f} | {row[2]:.2f}")

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            continue
        category = input("Enter category (e.g., Food, Travel): ")
        date = input("Enter date (YYYY-MM-DD): ")
        add_expense(amount, category, date)
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        category_summary()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")

conn.close()