import re
import tkinter

root = tkinter.Tk()
root.title("Calculator")
root.geometry("360x520")

for col in range(4):
    root.grid_columnconfigure(col, weight=1, uniform="calc_col")

for row in range(6):
    root.grid_rowconfigure(row, weight=1 if row > 0 else 0)

display = tkinter.Entry(root, font=("Arial", 22), justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
display.insert(0, "0")


def reset_display():
    display.delete(0, tkinter.END)
    display.insert(0, "0")


def append_value(value):
    displayed_text = display.get()
    if displayed_text == "Error":
        display.delete(0, tkinter.END)
        displayed_text = ""
    if displayed_text == "0" and value not in ("+", "-", "×", "x", "÷", "^", "(", ")"):
        display.delete(0, tkinter.END)
        display.insert(0, value)
    else:
        display.insert(tkinter.END, value)

def calculate():
    displayed_text = display.get()
    converted_expression = displayed_text.replace("×", "*").replace("x", "*").replace("÷", "/").replace("^", "**")
    converted_expression = re.sub(r"\b0+(\d+)", r"\1", converted_expression)
    try:
        result = eval(converted_expression, {"__builtins__": None}, {})
        display.delete(0, tkinter.END)
        display.insert(0, str(result))
    except Exception:
        display.delete(0, tkinter.END)
        display.insert(0, "Error")

for idx, num in enumerate(["1", "2", "3", "4"]):
    btn = tkinter.Button(root, text=num, font=("Arial", 16), command=lambda v=num: append_value(v))
    btn.grid(row=1, column=idx, padx=4, pady=4, sticky="nsew")

for idx, num in enumerate(["5", "6", "7", "8"]):
    btn = tkinter.Button(root, text=num, font=("Arial", 16), command=lambda v=num: append_value(v))
    btn.grid(row=2, column=idx, padx=4, pady=4, sticky="nsew")

btn_9 = tkinter.Button(root, text="9", font=("Arial", 16), command=lambda: append_value("9"))
btn_9.grid(row=3, column=0, padx=4, pady=4, sticky="nsew")

btn_0 = tkinter.Button(root, text="0", font=("Arial", 16), command=lambda: append_value("0"))
btn_0.grid(row=3, column=1, padx=4, pady=4, sticky="nsew")

btn_reset = tkinter.Button(root, text="Reset", font=("Arial", 15), command=reset_display)
btn_reset.grid(row=3, column=2, padx=4, pady=4, sticky="nsew")

btn_eq = tkinter.Button(root, text="=", font=("Arial", 16), command=calculate)
btn_eq.grid(row=3, column=3, padx=4, pady=4, sticky="nsew")

ops_row_4 = [("+", "+"), ("-", "-"), ("×", "×"), ("÷", "÷")]
for idx, (label, val) in enumerate(ops_row_4):
    btn = tkinter.Button(root, text=label, font=("Arial", 16), command=lambda v=val: append_value(v))
    btn.grid(row=4, column=idx, padx=4, pady=4, sticky="nsew")

ops_row_5 = [("^", "^"), ("(", "("), (")", ")")]
for idx, (label, val) in enumerate(ops_row_5):
    btn = tkinter.Button(root, text=label, font=("Arial", 16), command=lambda v=val: append_value(v))
    btn.grid(row=5, column=idx, padx=4, pady=4, sticky="nsew")

root.mainloop()