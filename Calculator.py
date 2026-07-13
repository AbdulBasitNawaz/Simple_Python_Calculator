import customtkinter as ct
import sys
import os

app = ct.CTk()
app.geometry("320x470")
app.title("Simple Calculator")

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.abspath(relative_path)
app.iconbitmap(resource_path("SimCal.ico"))

def buttonMaker(title, xaxis, yaxis, returnsValue=None, w=80, h=60, fg_clr="#5a5a5a", hover_clr="#b1b1b1", text_clr="#ffffff"):

    button = ct.CTkButton(
        master = app,
        width=w,       
        height=h,
        corner_radius=10,
        text = title,

        fg_color=fg_clr,      
        text_color=text_clr,    
        hover_color=hover_clr,   
        border_color="#1E1E1E", 
        border_width=2,          
        font=("Arial", 16, "bold"),

        command=lambda: press(returnsValue)
    )
    button.place(x=xaxis, y=yaxis)
    return button
    
EntryWindow = ct.CTkEntry(
    master=app,
    width=320, 
    height=170, 
    font=("Arial", 35), 
    fg_color="#1E1E1E",
    justify="right",
    border_width=0
)
EntryWindow.place(x=0,y=0)

def clear():
    EntryWindow.delete(0, ct.END)

def backspace():
    current = EntryWindow.get()
    EntryWindow.delete(0, ct.END)
    EntryWindow.insert(0, current[:-1])

def press(value):
    if value == "C":
        clear()
        return
    if value == "⌫":
        backspace()
        return
    if value == "=":
        try:
            expression = EntryWindow.get().replace("^", "**")
            result = eval(expression)
            EntryWindow.delete(0, ct.END)
            EntryWindow.insert(0, str(result))
        except:
            EntryWindow.delete(0, ct.END)
            EntryWindow.insert(0, "Error")
        return
    
    currentValue = EntryWindow.get()
    if value == "-" or value == "+" or value == "/" or value == "*" or value == "^":
        if currentValue and currentValue[-1] == value:
            return
    
    current = EntryWindow.get()
    EntryWindow.delete(0, ct.END)
    EntryWindow.insert(0, current + str(value))

buttonMaker("0", 0, 410, "0", 160)
buttonMaker(".", 160, 410, ".")
buttonMaker("=", 240, 410, "=", 80, 60, "#ffc232", "#ffe3a2", "#000000")


buttonMaker("1", 0, 350, "1")
buttonMaker("2", 80, 350, "2")
buttonMaker("3", 160, 350, "3")
buttonMaker("+", 240, 350, "+", 80, 60, "#ffc232", "#ffe3a2", "#000000")

buttonMaker("4", 0, 290, "4")
buttonMaker("5", 80, 290, "5")
buttonMaker("6", 160, 290, "6")
buttonMaker("-", 240, 290, "-", 80, 60, "#ffc232", "#ffe3a2", "#000000")
    
buttonMaker("7", 0, 230, "7")
buttonMaker("8", 80, 230, "8")
buttonMaker("9", 160, 230, "9")
buttonMaker("*", 240, 230, "*", 80, 60, "#ffc232", "#ffe3a2", "#000000")

buttonMaker("C", 0, 170, "C", 80, 60, "#f4f4f4", "#ffffff", "#000000")
buttonMaker("⌫", 80, 170, "⌫", 80, 60, "#f4f4f4", "#ffffff", "#000000")
buttonMaker("^", 160, 170, "^", 80, 60, "#f4f4f4", "#ffffff", "#000000")
buttonMaker("/", 240, 170, "/", 80, 60, "#ffc232", "#ffe3a2", "#000000")


app.mainloop()