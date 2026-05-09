from tkinter import *

win = Tk()
win.geometry("500x500")
win.title("Root Window")
win.configure(bg="grey")


def MakeTopWindow():
    top = Toplevel(master=win)
    top.geometry("200x200")
    top.configure(bg="grey")
    top.title("Top Window")

    lable2 = Label(master=top,text="This is the top window",bg="grey",font=("Arial",15))
    lable2.pack()
    top.mainloop()

lable = Label(text="This is the root window",bg="grey",font=("Arial",24))
button = Button(text="Click to make a top window",bg="grey",relief=RAISED,bd=2,font=("Arial",15),command=MakeTopWindow)


lable.pack()
button.pack()
win.mainloop()