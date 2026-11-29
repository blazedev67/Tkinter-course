from tkinter import *
import time

WIDTH = 500
HEIGHT = 500
xVelocity = 3
yVelocity = 4

window = Tk()

canvas = Canvas(window,width=WIDTH,height=HEIGHT)
canvas.pack()

bg_photo = PhotoImage(file='./photos/cozy.png')
background = canvas.create_image(0,0,image=bg_photo,anchor=NW)
canvas.tag_lower(background)

photo = PhotoImage(file='./photos/tea.png')
my_image = canvas.create_image(0,0,image=photo,anchor=NW)

image_width = photo.width()
image_height = photo.height()

while True:
    coordinates = canvas.coords(my_image)
    print(coordinates)
    if(coordinates[0] >= (WIDTH - image_width) or coordinates[0]<0):
        xVelocity = -xVelocity 
    if(coordinates[1] >= (WIDTH - image_height) or coordinates[1]<0):
            yVelocity = -yVelocity 

    canvas.move(my_image,xVelocity,yVelocity)
    window.update()
    time.sleep(0.01)



window.mainloop()