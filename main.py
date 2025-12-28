from tkinter import *
from datetime import date
root = Tk()
root.title("Getting started with widgets")
root.geometry("400x300")
lbl = Label(root, text="Hello, Tkinter!", fg="white", bg="#72F5F0",height=1, width=300)
nambe_lbl =  Label(text="full name",bg="#3895D3")
name_entry=Entry()
def display():
    name = name_entry.get()
    global Message
    Message = "Welcome to the Application! \nTodays date is:"
    greet="Hello"  + name + "\n"
    text_box.insert(END,greet)
    text_box.insert(END,Message)
    text_box.insert(END, date.today())
text_box=Text(height=3)
btn=Button(text="Begin",command=display,height=1,bg="#1261A0",fg="white",)
lbl.pack()
nambe_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()

