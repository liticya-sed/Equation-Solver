import tkinter as tk
from math import sqrt


def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())

        if a == 0:
            result.config(text="a must not be zero")
            return

        delta = b**2 - 4*a*c

        if delta > 0:
            x1 = (-b - sqrt(delta)) / (2*a)
            x2 = (-b + sqrt(delta)) / (2*a)

            result.config(
                text=f"x1 = {round(x1, 3)}\nx2 = {round(x2, 3)}"
            )

        elif delta == 0:
            x0 = -b / (2*a)
            result.config(text=f"x0 = {round(x0, 3)}")

        else:
            result.config(text="No real solutions")

    except ValueError:
        result.config(text="Please enter valid numbers")


window = tk.Tk()
import sys
import os

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))
window.iconbitmap(os.path.join(base_path, "quadratic_solver_icon.ico"))
window.configure(bg="#F8D7E3")
window.title("Quadratic Equation Solver")
window.geometry("350x400")

title = tk.Label(
    window,
    text="ax² + bx + c = 0",
    bg="#F8D7E3",
    fg="#71465A",
    font=("Arial", 20)
)
title.pack(pady=15)

tk.Label(window, text="Enter a:",
         bg="#F8D7E3",
         fg="#71465A").pack()
entry_a = tk.Entry(window, bg="#FFF0F5",
                            fg="#71465A" )
entry_a.pack()

tk.Label(window, text="Enter b:",
         bg="#F8D7E3",
         fg="#71465A").pack()
entry_b = tk.Entry(window, bg="#FFF0F5",
                            fg="#71465A" )
entry_b.pack()

tk.Label(window, text="Enter c:",
         bg="#F8D7E3",
         fg="#71465A").pack()
entry_c = tk.Entry(window, bg="#FFF0F5",
                            fg="#71465A" )
entry_c.pack()

button = tk.Button(
    window,
    text="Calculate",
    bg="#F8D7E3",
    command=calculate
)
button.pack(pady=20)

result = tk.Label(window, text="", font=("Arial", 16))
result.pack(pady=10)

window.mainloop()
