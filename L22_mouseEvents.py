from tkinter import *

def doSomething(event):
    print('mouse coordinates:'+ str(event.x)+ ','+str(event.y))


window = Tk()

# <Button-1> left mouse click
# <Button-2> scroll wheel click
# <Button-3> # right mouse click

# window.bind("<Button-1>",doSomething)
# window.bind("<ButtonRelease>",doSomething)

# window.bind("<Enter>",doSomething) #enter the window
# window.bind("<Leave>",doSomething)
window.bind("<Motion>",doSomething) #where the mouse moved

window.mainloop()