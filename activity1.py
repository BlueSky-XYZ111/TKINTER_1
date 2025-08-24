from tkinter import *

window = Tk()
window.title("Tkinter Sample Window ")
window.geometry("300x300")

#label
greeting = Label(text="Hello" , fg = "black", bg ="White")
greeting.pack()

#button
button = Button(text="Click" , fg = "white", bg ="black")
button.pack()

#entry
entry = Entry(fg = "white", bg ="magenta" , width = 30)
entry.pack()

frame = Frame(master = window , relief = RAISED , borderwidth = 5)
frame.pack()

label= Label(master = frame , text = "Sample frame ", bg = "light blue")
label.pack()

textbox = Text(fg = "green", bg = "yellow")
textbox.pack()

window.mainloop()