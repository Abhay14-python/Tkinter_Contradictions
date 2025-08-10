import tkinter as tk
from tkinter import ttk

# setup
window = tk.Tk()
window.title("Buttons")
window.geometry("300x300")


# check button
def close():
    if check_var.get() == check1_var.get():
        check1_var.set(5)

def close1():
    if check_var.get() == check1_var.get():
        check_var.set(5)

check_var = tk.StringVar()
check = ttk.Checkbutton(
    window , 
    text = "do you aggree?" , 
    command = close , 
    variable = check_var , 
    onvalue = 10 , 
    offvalue = 5)
check.pack(pady = 5)

check1_var = tk.StringVar()
check1 = ttk.Checkbutton(
    window , 
    text = "Do you not agree" , 
    command = close1 , 
    variable = check1_var , 
    onvalue = 10 , 
    offvalue = 5)
check1.pack(pady = 5)
# radio buttons
radio_val = tk.IntVar()
radio = ttk.Radiobutton(
    window , 
    text = "Have you aggreed?" , 
    value = 1 , 
    # command = lambda:print(radio_val.get()) , 
    variable = radio_val)
radio.pack(pady = 5)

radio1 = ttk.Radiobutton(
    window , 
    text = "Have you not aggreed?" , 
    value = 2 , 
    # command = lambda:print(radio_val.get()) , 
    variable = radio_val)
radio1.pack(pady = 5)

# button
def button_func():
    label["text"] = "Pressing the button shows this"
button = ttk.Button(
    window ,
    text = "Press for Some Text" ,
    command = button_func)
button.pack(pady = 5)
# button 2
def button1_func():
    label["text"] = " "
button1 = ttk.Button(
    window ,
    text = "Erases The Text" ,
    command = button1_func )
button1.pack(pady = 5)

# label
label = ttk.Label(window , text = " ")
label.pack(pady = 5)

# run
window.mainloop()