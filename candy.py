# kinter in python
from tkinter import *

window = Tk()
window.title('this is an simple window')
window.geometry('300x300')

greeting = Label(text='hello world',fg='black',bg='white')
button = Button(text='call me',bg='black',fg='white')
enter = Entry(fg='yellow',bg='blue',width=50)
greeting.pack()
button.pack()
enter.pack()
frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label(master=frame, text='Sample Frame')
label.pack()

textbox = Text(fg='green',bg='yellow')
textbox.pack()

window.mainloop()