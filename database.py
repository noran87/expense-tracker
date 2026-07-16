import sqlite3

def get_connection():
    return sqlite3.connect("expenses.db")

def add_expense(category, amount):
    connection = get_connection()
    cursor = connection.cursor()
           
    cursor.execute(
        """
        INSERT INTO expenses (category, amount)
        VALUES (?, ?)
        """, (category, amount)
        )
    
    connection.commit()
    connection.close()
       
def get_expenses():
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """ 
        SELECT id, category, amount FROM expenses
        ORDER BY id
        """
        )
    
    expenses = cursor.fetchall()
    connection.close()
    return expenses
        
def get_total():
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """ 
        SELECT SUM(amount) FROM expenses
        """
        )
    total = cursor.fetchone()
    connection.close()
    
    if total[0] is None:
        return 0
    
    return total[0]

def get_expense_by_id(expense_id):
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """
        SELECT id, category, amount
        FROM expenses
        WHERE id = ?
        """, (expense_id,)
    )
    expense = cursor.fetchone()
    connection.close()
    return expense
    
    
def edit_expense(expense_id, category, amount):
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """
        UPDATE expenses
        SET category = ?, amount = ?
        WHERE id = ?
        """, (category, amount, expense_id)
    )
    
    connection.commit()
    connection.close()
    
def delete_expense(expense_id):
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """
        DELETE FROM expenses
        WHERE id = ?
        """, (expense_id,)
    )
    
    deleted = cursor.rowcount
    
    connection.commit()
    connection.close()
        
    return deleted    

def get_spending_by_category():
    connection = get_connection()
    cursor = connection.cursor()
    
    cursor.execute(
        """
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category 
        ORDER BY total DESC
        """
    )
    spending_by_category = cursor.fetchall()
    connection.close()
    return spending_by_category
    
            