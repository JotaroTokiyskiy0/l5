import tkinter as tk

def button_click(number):
    current = entry_display.get()
    entry_display.delete(0, tk.END)
    entry_display.insert(tk.END, current + str(number))

def button_clear():
    entry_display.delete(0, tk.END)

def button_equal():
    try:
        expression = entry_display.get()
        result = str(eval(expression))
        entry_display.delete(0, tk.END)
        entry_display.insert(tk.END, result)
    except Exception:
        entry_display.delete(0, tk.END)
        entry_display.insert(tk.END, "Ошибка")

root = tk.Tk()
root.title("Простейший Калькулятор")

entry_display = tk.Entry(root, width=20, font=("Arial", 16), borderwidth=2, relief="ridge")
entry_display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
    ('=', 5, 0, 4)
]

for (text, row, col, *span) in buttons:
    colspan = span[0] if span else 1
    if text.isdigit() or text == '.':
        cmd = lambda t=text: button_click(t)
    elif text == 'C':
        cmd = button_clear
    elif text == '=':
        cmd = button_equal
    else:
        cmd = lambda t=text: button_click(t)

    btn = tk.Button(root, text=text, command=cmd, height=2, width=5, font=("Arial", 14))
    btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)

for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()