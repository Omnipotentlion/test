import os
import csv
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "data.csv"

# 1. Initialize the File
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Email", "Phone"])

# 2. Function to Save Data
def save_to_csv():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    if name and email and phone:
        # 'a' mode means Append (add to the end without deleting)
        with open(FILE_NAME, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([name, email, phone])
        
        # Clear entries for the next user
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        messagebox.showinfo("Success", "Data recorded successfully!")
    else:
        messagebox.showwarning("Incomplete", "Please fill out all fields.")

# 3. GUI Setup
root = tk.Tk()
root.title("Internship Entry Form")
root.geometry("350x200")

# Labels & Entries
tk.Label(root, text="Name:").grid(row=0, column=0, pady=10, padx=10)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1)

tk.Label(root, text="Email:").grid(row=1, column=0, pady=10, padx=10)
email_entry = tk.Entry(root)
email_entry.grid(row=1, column=1)

tk.Label(root, text="Phone:").grid(row=2, column=0, pady=10, padx=10)
phone_entry = tk.Entry(root)
phone_entry.grid(row=2, column=1)

# Submit Button
btn = tk.Button(root, text="Submit Data", command=save_to_csv, bg="green", fg="white")
btn.grid(row=3, column=0, columnspan=2, pady=15)

root.mainloop()