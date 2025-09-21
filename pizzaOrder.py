from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
import pyautogui

w,h = pyautogui.size()
screen = Tk()
 
screen.config(background = "red")
screen.geometry(f"{w}x{h}")
screen.title("Pizza Order")

Label(screen, text = "Supreme Pizza", foreground = "black", background= "red", font = "Consalas 30 bold underline").place(x = w/2, y = 40, anchor="center")

frame1 = Frame(screen, width= 1000, height=800, border= 12)
frame1.pack_propagate(False)
frame1.pack(side=LEFT)

Label(frame1, text = "Select your pizza", foreground = "black", background="red", font = "Consalas 20 bold").grid(row = 0, column = 0, padx = 10, pady = 5)

pizzaCombo = Combobox(frame1, values=["Magarita", "Pepperoni", "Stuffed Crust", "Tandoori Chicken", "Pineapple","Mushroom", "Vegetable"])
pizzaCombo.grid(row  =0, column=1)

Radiobutton(frame1, text="S", value = "S", ).grid(row = 1, column=0)
screen.mainloop()