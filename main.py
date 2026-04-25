import tkinter as tk
import string

def check_strength():
    password = entry.get()
    score = 0
    suggestions = ""

    if len(password) >= 8:
        score += 1
    else:
        suggestions += "- Use at least 8 characters\n"

    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions += "- Add uppercase letter\n"

    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions += "- Add lowercase letter\n"

    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions += "- Add digit\n"

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions += "- Add special character\n"

    # Strength decision
    if score <= 2:
        result = "Weak ❌"
        color = "red"
    elif score <= 4:
        result = "Medium ⚠️"
        color = "orange"
    else:
        result = "Strong ✅"
        color = "green"

    # Strength bar
    bar = "█" * score + "░" * (5 - score)

    # Update GUI
    result_label.config(text=f"Strength: {result} {bar}", fg=color)

    if suggestions:
        suggestion_label.config(text=suggestions)
    else:
        suggestion_label.config(text="Good password 👍")


# GUI Part
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x400")
root.resizable(False, False)

title = tk.Label(root, text="Password Strength Checker", font=("Arial", 14, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry.pack(pady=10)

show_var = tk.IntVar()
def toggle_password():
    if show_var.get() == 1:
        entry.config(show="")
    else:
        entry.config(show="*")

show_checkbox = tk.Checkbutton(root, text="Show Password", variable=show_var, command=toggle_password)
show_checkbox.pack()

check_btn = tk.Button(root, text="Check Strength", command=check_strength, font=("Arial", 11))
check_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=5)

suggestion_label = tk.Label(root, text="", font=("Arial", 10), justify="left")
suggestion_label.pack(pady=5)

root.mainloop()