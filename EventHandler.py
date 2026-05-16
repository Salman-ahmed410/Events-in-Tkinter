from tkinter import *

Window = Tk()
Window.title("Event Handler")
Window.geometry("1024x768")

def handleKeypress(event):
    """prints the character from the key that was pressed"""
    print(event.char)

Window.bind("<Key>", handleKeypress)

def clickHandler(event):
    print("\nthe button was clicked")

button = Button(Window, text="Click Me",bg="black",fg="white",font=("Arial",32)).pack(pady=20)

Window.bind("<Button-1>", clickHandler)

Window.mainloop()