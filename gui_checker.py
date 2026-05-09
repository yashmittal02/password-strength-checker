import re
import random
import string
import tkinter as tk


# Function to check password strength
def check_password(event=None):

    password = entry.get()
    strength = 0

    # Checks
    if len(password) >= 8:
        strength += 1

    if re.search("[A-Z]", password):
        strength += 1

    if re.search("[a-z]", password):
        strength += 1

    if re.search("[0-9]", password):
        strength += 1

    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Strength Meter
    meter = "█" * strength + "░" * (5 - strength)

    # Result
    if strength <= 2:
        result.config(
            text=f"Weak Password\n{meter}",
            fg="red"
        )

    elif strength <= 4:
        result.config(
            text=f"Medium Password\n{meter}",
            fg="orange"
        )

    else:
        result.config(
            text=f"Strong Password\n{meter}",
            fg="lightgreen"
        )


# Show/Hide Password
def toggle_password():

    if entry.cget("show") == "*":
        entry.config(show="")
        show_button.config(text="Hide Password")

    else:
        entry.config(show="*")
        show_button.config(text="Show Password")


# Generate Password
def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()"
    )

    password = "".join(random.choice(characters) for i in range(12))

    entry.delete(0, tk.END)
    entry.insert(0, password)

    check_password()


# Main Window
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("450x400")
window.config(bg="#121212")


# Heading
title = tk.Label(
    window,
    text="Password Strength Checker",
    font=("Arial", 18, "bold"),
    bg="#121212",
    fg="white"
)
title.pack(pady=20)


# Password Entry
entry = tk.Entry(
    window,
    width=30,
    font=("Arial", 14),
    show="*",
    bg="#1e1e1e",
    fg="white",
    insertbackground="white"
)
entry.pack(pady=10)

# Live Checking
entry.bind("<KeyRelease>", check_password)


# Show Password Button
show_button = tk.Button(
    window,
    text="Show Password",
    font=("Arial", 11),
    command=toggle_password,
    bg="#333333",
    fg="white"
)
show_button.pack(pady=10)


# Generate Password Button
generate_button = tk.Button(
    window,
    text="Generate Strong Password",
    font=("Arial", 11),
    command=generate_password,
    bg="#333333",
    fg="white"
)
generate_button.pack(pady=10)


# Result Label
result = tk.Label(
    window,
    text="",
    font=("Arial", 14, "bold"),
    bg="#121212",
    fg="white"
)
result.pack(pady=20)


# Run App
window.mainloop()