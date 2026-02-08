import customtkinter as ctk
import tkinter as tk
from utils import resize_image, create_employee,connect_to_database,authenticate_user
import subprocess,sys,re

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# MAIN WINDOW
home_window = ctk.CTk()
home_window.title("Home")
home_window.geometry("500x500")
home_window.resizable(False, False)
home_window.configure(fg_color="white")

# COLORS & FONTS
frame_color = "#cce6ff"
button_color = "#164085"
hover_color = "#3366cc"
text_color = "black"


title_label = ctk.CTkLabel(
    home_window,
    text="Welcome to Speedy Rentals",
    font=( "Arial", 30,"bold"),
    text_color="#1a1a1a"
)
title_label.place(relx=0.5, y=20, anchor="n")


# FRAME
home_frame = ctk.CTkFrame(home_window, width=300, height=250, corner_radius=20, fg_color=frame_color)
home_frame.place(x=100, y=120)


# Login
login_label = ctk.CTkLabel(home_frame, text="Already have an account?",font=( "Arial", 16))
login_label.place(x=50, y=30)

#  login BUTTON
login_btn = ctk.CTkButton(home_frame,text="Login", fg_color=button_color,
                          text_color="white", hover_color=hover_color,
                          corner_radius=10, width=50, height=35,
                          command=lambda: subprocess.Popen([sys.executable, "Login.py"]))
login_btn.place(x=120, y=70)


# signup
signup_label = ctk.CTkLabel(home_frame, text="New here?",font=( "Arial", 16))
signup_label.place(x=110, y=150)


signup_btn = ctk.CTkButton(home_frame,text="Signup", fg_color=button_color,
                      text_color="white", hover_color=hover_color,
                          corner_radius=10, width=50, height=35,
                          command=lambda: subprocess.Popen([sys.executable, "signup.py"]))
signup_btn.place(x=120, y=180)

home_window.mainloop()