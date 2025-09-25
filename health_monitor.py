import tkinter as tk
from tkinter import messagebox
import sqlite3

# ================= Database Setup =================
conn = sqlite3.connect('health_data.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS health_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    condition TEXT NOT NULL,
    value TEXT NOT NULL,
    date TEXT NOT NULL
)
''')
conn.commit()

# ================= Functions =================
def save_record():
    condition = condition_var.get()
    value = value_entry.get()
    date = date_entry.get()
    
    if not condition or not value or not date:
        messagebox.showerror("Error", "All fields are required")
        return
    
    cursor.execute("INSERT INTO health_records (condition, value, date) VALUES (?, ?, ?)",
                   (condition, value, date))
    conn.commit()
    messagebox.showinfo("Success", "Record saved!")
    value_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    show_records()

def show_records():
    cursor.execute("SELECT * FROM health_records")
    records = cursor.fetchall()
    records_text.delete('1.0', tk.END)
    for record in records:
        records_text.insert(tk.END, f"ID:{record[0]} | {record[1]} = {record[2]} on {record[3]}\n")

# ================= GUI Setup =================
root = tk.Tk()
root.title("Health Monitoring App")
root.geometry("500x500")

tk.Label(root, text="Select Condition:").pack()
condition_var = tk.StringVar(value="Blood Sugar")
tk.OptionMenu(root, condition_var, "Blood Sugar", "Blood Pressure", "Heart Rate").pack()

tk.Label(root, text="Value:").pack()
value_entry = tk.Entry(root)
value_entry.pack()

tk.Label(root, text="Date (YYYY-MM-DD):").pack()
date_entry = tk.Entry(root)
date_entry.pack()

tk.Button(root, text="Save Record", command=save_record).pack(pady=10)

tk.Label(root, text="All Records:").pack()
records_text = tk.Text(root, height=15, width=60)
records_text.pack()

show_records()

root.mainloop()
