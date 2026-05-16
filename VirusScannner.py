from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Virus Scanner")
window.geometry("1024x768")
window.configure(bg="lightblue")

def msg():
    messagebox.showwarning("Alert!", "Virus Found")

button = Button(window, text="Scan for Viruses", command=msg, relief=RAISED, bg="black", fg="white", font=("Arial", 32))
button.pack(pady=20)

window.mainloop()