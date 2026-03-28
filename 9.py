import tkinter as tk
import random

def change_color():
    colors = ["red", "green", "blue", "yellow", "orange", "purple", "pink", "cyan", "magenta", "brown"]
    new_color = random.choice(colors)
    canvas_panel.config(bg=new_color)
    color_button.config(text=f"Цвет: {new_color.capitalize()}")

root = tk.Tk()
root.title("Цветная панель")

canvas_panel = tk.Canvas(root, width=300, height=200, bg="white", highlightthickness=2, highlightbackground="black")
canvas_panel.pack(pady=10)

color_button = tk.Button(root, text="Изменить цвет", command=change_color, font=("Arial", 14))
color_button.pack(pady=10)

root.mainloop()