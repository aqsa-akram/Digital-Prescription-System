#from tkinter import *

# window=Tk()
# window.title('add image')
# window=Canvas(window,width=450,height=293)
# window.pack()
# image=PhotoImage(file='C:\Users\i.tech computers\Pictures\doctor.png')
# window.create_image(0,0,anchor=NW,image=image)
# window.mainloop()

import tkinter
from tkinter import PhotoImage
import ttkbootstrap as tb
from ttkbootstrap.constants import *
root=tkinter.Tk()

def open_next_screen():
    print("Next form will open here...")

    root = tb.Window(themename="cosmo")  # Theme: cosmo, flatly, darkly, etc.

root.resizable(True, True)

frame = tkinter.Frame(root, bg="#e7f3ff")  # light blue background
frame.pack(fill=BOTH, expand=True)

title =tkinter.Label(frame, text="Digital Prescription System", font=("jokerman", 40 , "bold"), bg="#e6f2ff", fg="#003366")
title.pack(pady=40)

quote =tkinter.Label (frame, text="Your health is our priority", font=("Arial", 20 , "italic"), bg="#e6f2ff", fg="#336699")
quote.pack(pady=20)




root.title("My App")
root.geometry("750x750")
image_path=PhotoImage(file=r"C:\Users\i.tech computers\Downloads\png-transparent-medical-service-background-smartphone-clinic-elements-thumbnail.png")
bg_image=tkinter.Label(root,image=image_path)
bg_image.pack()


start_button = tb.Button(frame, text="Start", bootstyle="success", command=open_next_screen, width=20)
start_button.pack(pady=30)

# Start GUI
root.mainloop()

# root.mainloop()




