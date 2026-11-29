from tkinter import *

def doSomething(event):
    # print('You pressed : ' + event.keysym)
    label.config(text=event.keysym)


window = Tk()

window.bind('<Key>',doSomething)

label = Label(window,font=('Helvetica',80),
              padx=100,
              pady=100)
label.pack()

window.mainloop()