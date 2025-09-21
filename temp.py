from tkinter import *
from tkinter.ttk import *
import pyautogui

w, h = pyautogui.size()
screen = Tk()

screen.config(background="lime")
screen.geometry(f"{w}x{h}")
screen.title("Temperature Converter")

Label(screen, text="Temperature Converter", foreground="black", background="lime",font="Consolas 40 bold underline").place(x=w/2 - 250, y=25)
Label(screen, text="Enter Temperature", foreground="black", background="lime",font="Consolas 20 bold underline").place(x=100, y=200)
Label(screen, text="Convert From", foreground="black", background="lime",font="Consolas 20 bold underline").place(x=100, y=300)

temp_entry = Entry(screen, width=100)
temp_entry.place(x=400, y=200)

conversion_type = StringVar()
conversion_type.set("Celsius to Fahrenheit")
dropdown = OptionMenu(screen, conversion_type, "Celsius to Fahrenheit", "Fahrenheit to Celsius")
dropdown.config(width=30)
dropdown.place(x=400, y=300)

result_label = Label(screen, text="", foreground="black", background="lime",font="Consolas 20 bold")
result_label.place(x=w/2 - 250, y=400)

def convert_temp():
    temp = float(temp_entry.get())
    if conversion_type.get() == "Celsius to Fahrenheit":
        result = (temp * 9/5) + 32
        result_label.config(text=f"{temp}°C = {result:.2f}°F")
    else:
        result = (temp - 32) * 5/9
        result_label.config(text=f"{temp}°F = {result:.2f}°C")

Button(screen, text="Convert", command=convert_temp).place(x=w/2 - 50, y=500)

screen.mainloop()
