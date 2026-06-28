import customtkinter as ctk
import string
import random
import math
import requests
import hashlib
from reportlab.pdfgen import canvas
# ----------------------------
# Theme
# ----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ----------------------------
# Show / Hide Password
# ----------------------------
def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
        show_button.configure(text="🙈 Hide")
    else:
        password_entry.configure(show="*")
        show_button.configure(text="👁 Show")

def update_length(value):
    length_label.configure(
        text=f"Password Length: {int(value)}"
    )        

def generate_password():

    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    number = random.choice(string.digits)
    special = random.choice("!@#$%^&*?")

    length = int(length_slider.get()) - 4

    remaining = "".join(
        random.choice(
            string.ascii_letters +
            string.digits +
            "!@#$%^&*?"
        )
        for _ in range(length)
    )

    password_list = list(
        uppercase +
        lowercase +
        number +
        special +
        remaining
    )

    random.shuffle(password_list)

    password = "".join(password_list)

    password_entry.delete(0, "end")
    password_entry.insert(0, password)

    check_password()

def copy_password():
    password = password_entry.get()

    app.clipboard_clear()
    app.clipboard_append(password)
    app.update()

    copy_status.configure(
        text="✅ Password Copied Successfully!",
        text_color="lightgreen"
    )

from datetime import datetime

def export_pdf():

    pdf = canvas.Canvas("CyberGuard_Report.pdf")

    pdf.setTitle("CyberGuard Password Security Report")

    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(120, 800, "CyberGuard Password Security Report")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 770, f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")

    y = 730

    pdf.drawString(50, y, score_label.cget("text"))
    y -= 25

    pdf.drawString(50, y, strength_label.cget("text"))
    y -= 25

    pdf.drawString(50, y, crack_time_label.cget("text"))
    y -= 25

    pdf.drawString(50, y, entropy_label.cget("text"))
    y -= 25

    pdf.drawString(50, y, breach_label.cget("text"))
    y -= 40

    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(50, y, "Security Recommendations")
    y -= 25

    suggestions = suggestion_box.cget("text")

    pdf.setFont("Helvetica", 12)

    for line in suggestions.split("\n"):
        pdf.drawString(60, y, line)
        y -= 20

    pdf.save()

    copy_status.configure(
        text="📄 Report Saved as CyberGuard_Report.pdf",
        text_color="lightgreen"
    )
def check_breach(password):

    sha1_password = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    first5 = sha1_password[:5]
    remaining = sha1_password[5:]

    response = requests.get(
        f"https://api.pwnedpasswords.com/range/{first5}"
    )

    if response.status_code != 200:
        return None

    hashes = response.text.splitlines()

    for line in hashes:
        hash_suffix, count = line.split(":")
        if hash_suffix == remaining:
            return int(count)

    return 0
def check_password(event=None):

    password = password_entry.get()

    breach_count = check_breach(password)

    charset = 0

    if any(c.islower() for c in password):
        charset += 26

    if any(c.isupper() for c in password):
        charset += 26

    if any(c.isdigit() for c in password):
        charset += 10

    if any(c in string.punctuation for c in password):
        charset += len(string.punctuation)

    if len(password) > 0 and charset > 0:
        entropy = round(len(password) * math.log2(charset), 2)
    else:
        entropy = 0

    score = 0

    length = len(password)

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_number = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

   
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

    progress.set(score / 5)

    if score <= 2:
        strength = "🔴 Weak"
        crack_time = "⏱️ Estimated Crack Time: Few Seconds"

    elif score == 3:
        strength = "🟡 Medium"
        crack_time = "⏱️ Estimated Crack Time: Few Hours"

    elif score == 4:
        strength = "🟢 Strong"
        crack_time = "⏱️ Estimated Crack Time: Hundreds of Years"

    else:
        strength = "⭐ Very Strong"
        crack_time = "⏱️ Estimated Crack Time: Millions of Years"

    score_label.configure(
        text=f"Password Score : {score}/5"
    )

    strength_label.configure(
        text=f"Strength : {strength}"
    )

    crack_time_label.configure(
    text=crack_time
)
    entropy_label.configure(
        text=f"🔐 Entropy : {entropy} bits"
    )

    if breach_count is None:
        breach_label.configure(
            text="⚠️ Could not connect to breach database.",
            text_color="orange"
        )

    elif breach_count == 0:
        breach_label.configure(
            text="🟢 Password NOT found in known data breaches.",
            text_color="lightgreen"
        )

    else:
        breach_label.configure(
            text=f"🔴 Found {breach_count:,} times in data breaches!",
            text_color="red"
        )

    suggestions = ""

    suggestions += "✅ Length (8+)\n" if length >= 8 else "❌ Length (8+)\n"
    suggestions += "✅ Uppercase\n" if has_upper else "❌ Uppercase\n"
    suggestions += "✅ Lowercase\n" if has_lower else "❌ Lowercase\n"
    suggestions += "✅ Number\n" if has_number else "❌ Number\n"
    suggestions += "✅ Special Character\n" if has_special else "❌ Special Character\n"

    if score == 5:
        suggestions += "\n🎉 Excellent! Your password is secure."

    suggestion_box.configure(text=suggestions)

# ----------------------------
# Window
# ----------------------------
app = ctk.CTk()

frame = ctk.CTkScrollableFrame(app)
frame.pack(fill="both", expand=True)

app.title("CyberGuard Password Analyzer")

app.geometry("900x800")

app.resizable(True, True)

# ----------------------------
# Title
# ----------------------------
title = ctk.CTkLabel(
    frame,
    text="🔐 CyberGuard Password Analyzer",
    font=("Arial", 30, "bold")
)

title.pack(pady=25)

# ----------------------------
# Label
# ----------------------------
password_label = ctk.CTkLabel(
    frame,
    text="Enter Password",
    font=("Arial",18)
)

password_label.pack()

# ----------------------------
# Entry
# ----------------------------
password_entry = ctk.CTkEntry(
    frame,
    width=500,
    height=45,
    placeholder_text="Enter your password...",
    show="*",
    font=("Arial",16)
)

password_entry.pack(pady=15)

password_entry.bind("<KeyRelease>", check_password)

# ----------------------------
# Show Button
# ----------------------------
show_button = ctk.CTkButton(
    frame,
    text="👁 Show",
    command=toggle_password,
    width=150
)

show_button.pack()
generate_button = ctk.CTkButton(
    frame,
    text="🎲 Generate Password",
    command=generate_password,
    width=200,
    height=40
)

generate_button.pack(pady=10)

length_label = ctk.CTkLabel(
    frame,
    text="Password Length: 16",
    font=("Arial", 15)
)

length_label.pack(pady=(10,5))

length_slider = ctk.CTkSlider(
    frame,
    from_=8,
    to=32,
    number_of_steps=24,
    command=update_length
)

length_slider.pack(pady=5)

length_slider.set(16)

copy_button = ctk.CTkButton(
    frame,
    text="📋 Copy Password",
    command=copy_password,
    width=200,
    height=40
)

copy_button.pack(pady=10)

copy_status = ctk.CTkLabel(
    frame,
    text="",
    font=("Arial",14)
)

copy_status.pack()

export_button = ctk.CTkButton(
    frame,
    text="📄 Export Report",
    command=export_pdf,
    width=250,
    height=45
)

export_button.pack(pady=10)

# ----------------------------
# Progress Bar
# ----------------------------
progress = ctk.CTkProgressBar(
    frame,
    width=500,
    height=18
)

progress.pack(pady=25)

progress.set(0)

# ----------------------------
# Score
# ----------------------------
score_label = ctk.CTkLabel(
    frame,
    text="Password Score : 0/5",
    font=("Arial",18)
)

score_label.pack()

# ----------------------------
# Strength
# ----------------------------
strength_label = ctk.CTkLabel(
    frame,
    text="Strength : ",
    font=("Arial",22,"bold")
)

strength_label.pack(pady=10)

crack_time_label = ctk.CTkLabel(
    frame,
    text="⏱️ Estimated Crack Time:",
    font=("Arial",16)
)

crack_time_label.pack(pady=5)

entropy_label = ctk.CTkLabel(
    frame,
    text="🔐 Entropy : 0 bits",
    font=("Arial",16)
)

entropy_label.pack(pady=5)

breach_label = ctk.CTkLabel(
    frame,
    text="🛡️ Breach Status: Not Checked",
    font=("Arial", 16)
)

breach_label.pack(pady=5)
# ----------------------------
# Suggestions
# ----------------------------
suggestion_box = ctk.CTkLabel(
    frame,
    text="Start typing your password...",
    justify="left",
    font=("Arial",16)
)

suggestion_box.pack(pady=25)

app.mainloop()