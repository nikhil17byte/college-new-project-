import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Invalid Input", "Weight and height must be positive numbers.")
            return

        bmi = weight / (height ** 2)
        result = f"Your BMI is: {bmi:.2f}"

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        label_result.config(text=result)
        label_category.config(text=f"Category: {category}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")

# Create main window
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x250")
root.resizable(False, False)

# Labels and entries
tk.Label(root, text="Enter your weight (kg):").pack(pady=5)
entry_weight = tk.Entry(root)
entry_weight.pack()

tk.Label(root, text="Enter your height (m):").pack(pady=5)
entry_height = tk.Entry(root)
entry_height.pack()

tk.Button(root, text="Calculate BMI", command=calculate_bmi).pack(pady=10)

label_result = tk.Label(root, text="")
label_result.pack()

label_category = tk.Label(root, text="")
label_category.pack()

# Run the application
root.mainloop()