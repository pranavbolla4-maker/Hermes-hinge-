
import time
import tkinter as tk
from adafruit_servokit import ServoKit

# Servo setup
kit = ServoKit(channels=16)

# Servo positions
LATCH_LOCKED = 0
LATCH_OPEN = 90
LID_CLOSED = 10
LID_OPEN = 115

# PIN
correct_pin = "1967"
entered_pin = ""


# Open or close the box
def set_box_state(open_box):
    if open_box:
        status_var.set("UNLOCKING...")
        root.update()

        kit.servo[0].angle = LATCH_OPEN
        time.sleep(0.35)

        for angle in range(LID_CLOSED, LID_OPEN + 1, 3):
            kit.servo[1].angle = angle
            time.sleep(0.02)

        status_var.set("BOX OPEN")

    else:
        status_var.set("LOCKING...")
        root.update()

        for angle in range(LID_OPEN, LID_CLOSED - 1, -3):
            kit.servo[1].angle = angle
            time.sleep(0.02)

        time.sleep(0.35)
        kit.servo[0].angle = LATCH_LOCKED

        status_var.set("BOX LOCKED")


# Check the PIN
def press(key):
    global entered_pin

    if key == "CLR":
        entered_pin = ""
        display_var.set("")
        status_var.set("ENTER PIN")

    elif key == "OK":
        if entered_pin == correct_pin:
            display_var.set("****")
            set_box_state(True)
        else:
            display_var.set("")
            status_var.set("WRONG PIN")

        entered_pin = ""

    elif len(entered_pin) < 4:
        entered_pin += key
        display_var.set("*" * len(entered_pin))

        if len(entered_pin) == 4:
            status_var.set("PRESS OK")


# Lock the box
def lock_box():
    global entered_pin

    entered_pin = ""
    display_var.set("")
    set_box_state(False)
    status_var.set("ENTER PIN")


# Main window
root = tk.Tk()
root.title("Cart Vault")
root.attributes("-fullscreen", True)
root.configure(bg="#121212")

status_var = tk.StringVar(value="ENTER PIN")
display_var = tk.StringVar(value="")

# Title
tk.Label(
    root,
    text="CART VAULT",
    font=("Arial", 32, "bold"),
    fg="#00e676",
    bg="#121212"
).pack(pady=20)

# Status message
tk.Label(
    root,
    textvariable=status_var,
    font=("Arial", 22, "bold"),
    fg="#00e676",
    bg="#121212"
).pack(pady=15)

# PIN display
tk.Label(
    root,
    textvariable=display_var,
    font=("Courier", 36, "bold"),
    fg="white",
    bg="#1e1e1e",
    width=10
).pack(pady=15)

# Number buttons
grid = tk.Frame(root, bg="#121212")
grid.pack(pady=15)

buttons = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["CLR", "0", "OK"]
]

for r, row in enumerate(buttons):
    for c, label in enumerate(row):
        tk.Button(
            grid,
            text=label,
            font=("Arial", 22, "bold"),
            width=5,
            height=2,
            bg="#2c2c2c",
            fg="white",
            command=lambda l=label: press(l)
        ).grid(row=r, column=c, padx=8, pady=8)

# Lock button
tk.Button(
    root,
    text="LOCK BOX",
    font=("Arial", 18, "bold"),
    bg="#d32f2f",
    fg="white",
    padx=25,
    pady=12,
    command=lock_box
).pack(pady=20)


# Lock the box when the program starts
set_box_state(False)

root.mainloop()
