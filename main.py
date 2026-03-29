# from tkinter import*

# from PIL import Image, ImageTk
# from tkinter import PhotoImage
# # root.title("Digital Prescription System")
# #geometry("750x500")
# import ttkbootstrap as tb
# from ttkbootstrap.constants import *

# def open_next_screen():
#     print("Next form will open here...")
#     # Later yahan patient form call hoga

# # Main window
# root = tb.Window(themename="cosmo")  # Theme: cosmo, flatly, darkly, etc.

# root.resizable(False, False)


# # Background frame
# frame = Frame(root, bg="#e6f2ff")  # light blue background
# frame.pack(fill=BOTH, expand=True)

# # Title
# title = Label(frame, text="Digital Prescription System", font=("Helvetica", 22, "bold"), bg="#e6f2ff", fg="#003366")
# title.pack(pady=20)

# # Quote
# quote = Label(frame, text="Your health is our priority", font=("Arial", 14, "italic"), bg="#e6f2ff", fg="#336699")
# quote.pack(pady=5)

# # Load image
# try:
#     image = Image.open("doctor.png")
#     image = image.resize((200, 200))
#     img = ImageTk.PhotoImage(image)
#     img_label = Label(frame, image=img, bg="#e6f2ff")
#     img_label.image = img
#     img_label.pack(pady=10)
# except:
#     img_label = Label(frame, text="(doctor.png not found)", font=("Arial", 12), bg="#e6f2ff")
#     img_label.pack(pady=10)

# # image_path=PhotoImage(file=r"C:\Users\i.tech computers\Downloads\png-transparent-medical-service-background-smartphone-clinic-elements-thumbnail.png")
# # bg_image=tkinter.Lable()
# # window.mainloop()

# # Start button
# start_button = tb.Button(frame, text="Start", bootstyle="success", command=open_next_screen, width=20)
# start_button.pack(pady=30)

# # Start GUI
# root.mainloop()
import tkinter as tk
from tkinter import messagebox

def open_dashboard():
    root.destroy()
    import dashboard

root = tk.Tk()
root.title("Digital Prescription System")
root.geometry("600x400")
root.configure(bg="#e0f7fa")

title = tk.Label(root, text="Welcome to Digital Prescription System", font=("Helvetica", 18, "bold"), bg="#e0f7fa", fg="#00695c")
title.pack(pady=50)

start_button = tk.Button(root, text="Start", command=open_dashboard, font=("Helvetica", 14), bg="#00796b", fg="white", width=10)
start_button.pack(pady=20)

root.mainloop()
