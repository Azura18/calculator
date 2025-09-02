import tkinter as tk

def click_button(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Create main window
root = tk.Tk()
root.title("Calculator")

# Entry widget to show calculations
display = tk.Entry(root, font=("Arial", 20), borderwidth=2, relief="groove", justify='right')
display.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Button text and grid positions
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
    ('=', 5, 0, 4)
]

# Create buttons
for (text, row, col, colspan) in [(b[0], b[1], b[2], 1) if len(b) == 3 else b for b in buttons]:
    action = lambda x=text: click_button(x) if x not in ('=', 'C') else None
    if text == 'C':
        btn = tk.Button(root, text=text, font=("Arial", 18), command=clear_display)
    elif text == '=':
        btn = tk.Button(root, text=text, font=("Arial", 18), command=calculate)
    else:
        btn = tk.Button(root, text=text, font=("Arial", 18), command=action)
    btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew")

# Configure grid to expand buttons
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
