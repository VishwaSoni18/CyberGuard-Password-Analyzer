import tkinter as tk
from tkinter import ttk

# -----------------------------
# Show / Hide Password
# -----------------------------
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide Password")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show Password")


# -----------------------------
# Password Checker
# -----------------------------
def check_password(event=None):

    password = password_entry.get()

    length = len(password)

    has_upper = False
    has_lower = False
    has_number = False
    has_special = False

    score = 0

    for char in password:

        if char.isupper():
            has_upper = True

        if char.islower():
            has_lower = True

        if char.isdigit():
            has_number = True

        if not char.isalnum():
            has_special = True

    # Score
    if length >= 8:
        score += 1

    if has_upper:
        score += 1

    if has_lower:
        score += 1

    if has_number:
        score += 1

    if has_special:
        score += 1

    # Progress Bar
    progress["value"] = score * 20

    # Strength
    if score <= 2:
        strength = "🔴 Weak"
        color = "red"

    elif score == 3:
        strength = "🟡 Medium"
        color = "orange"

    elif score == 4:
        strength = "🟢 Strong"
        color = "green"

    else:
        strength = "⭐ Very Strong"
        color = "darkgreen"

    # Suggestions
    suggestions = ""

    if length < 8:
        suggestions += "• Minimum 8 characters\n"

    if not has_upper:
        suggestions += "• Add an uppercase letter\n"

    if not has_lower:
        suggestions += "• Add a lowercase letter\n"

    if not has_number:
        suggestions += "• Add a number\n"

    if not has_special:
        suggestions += "• Add a special character\n"

    if suggestions == "":
        suggestions = "🎉 Excellent! Your password is secure."

    score_label.config(text=f"Password Score : {score}/5")
    strength_label.config(text=f"Strength : {strength}", fg=color)
    suggestion_label.config(text=suggestions)


# -----------------------------
# Window
# -----------------------------
window = tk.Tk()

window.title("CyberGuard Password Analyzer")
window.geometry("650x600")
window.resizable(False, False)

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    window,
    text="🔐 CyberGuard Password Analyzer",
    font=("Arial",22,"bold")
)

title.pack(pady=20)

# -----------------------------
# Password Label
# -----------------------------
password_label = tk.Label(
    window,
    text="Enter Password",
    font=("Arial",13)
)

password_label.pack()

# -----------------------------
# Password Entry
# -----------------------------
password_entry = tk.Entry(
    window,
    width=35,
    font=("Arial",14),
    show="*"
)

password_entry.pack(pady=10)

# Live Checking
password_entry.bind("<KeyRelease>", check_password)

# -----------------------------
# Show Password Button
# -----------------------------
show_button = tk.Button(
    window,
    text="Show Password",
    command=toggle_password
)

show_button.pack(pady=5)

# -----------------------------
# Progress Bar
# -----------------------------
progress = ttk.Progressbar(
    window,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100
)

progress.pack(pady=20)

# -----------------------------
# Score
# -----------------------------
score_label = tk.Label(
    window,
    text="Password Score : 0/5",
    font=("Arial",14)
)

score_label.pack()

# -----------------------------
# Strength
# -----------------------------
strength_label = tk.Label(
    window,
    text="Strength : ",
    font=("Arial",16,"bold")
)

strength_label.pack(pady=10)

# -----------------------------
# Suggestions
# -----------------------------
suggestion_label = tk.Label(
    window,
    text="Start typing your password...",
    justify="left",
    wraplength=500,
    font=("Arial",12)
)

suggestion_label.pack(pady=20)

window.mainloop()
