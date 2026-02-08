import customtkinter as ctk
import tkinter as tk
from utils import resize_image, connect_to_database,authenticate_user
import mysql.connector
import subprocess
import sys

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# MAIN WINDOW
login_window = ctk.CTk()
login_window.title("Login")
login_window.geometry("1100x700")
login_window.resizable(False, False)
login_window.configure(fg_color="white")

# COLORS & FONTS
frame_color = "#cce6ff"
button_color = "#164085"
hover_color = "#3366cc"
text_color = "black"

# IMAGES
try:
    logo_icon = resize_image((55, 55), "images/Login/Logo.png")
    user_icon = resize_image((25, 25), "images/Login/user_icon.png")
    lock_icon = resize_image((25, 25), "images/Login/lock_icon.png")
    car_illustration = resize_image((500, 420), "images/Login/Login_car.png")
except Exception as e:
    print("Image load error:", e)
    logo_icon = user_icon = lock_icon = car_illustration = None

def on_login_click():
    username = username_entry.get()
    password = password_entry.get()

    # No spaces allowed validation
    if " " in username:
        message_var.set("Username must not contain spaces.")
        return
    if " " in password:
        message_var.set("Password must not contain spaces.")
        return

    # Empty field validations
    if username == "" and password == "":
        message_var.set("You must enter values for username and password.")
        return
    if username == "":
        message_var.set("Username cannot be empty.")
        return
    if password == "":
        message_var.set("Password cannot be empty.")
        return

    # Authenticate user
    state, response = authenticate_user(username, password)

    if response == "Invalid Username":
        message_var.set("User does not exist.")
        return

    if response == "Incorrect Password":
        message_var.set("Incorrect password. Please try again.")
        return

    if response == "Logged In":
        username, role = state  # get role from DB

        if role == 'admin':
            subprocess.Popen([sys.executable, 'admin_dashboard.py', username])

        if role == 'Employee':  # change to your actual role if different
            subprocess.Popen([sys.executable, 'employee_dashboard.py', username])
    login_window.destroy()

# LEFT SIDE FRAME
login_frame = ctk.CTkFrame(login_window, width=480, height=520, corner_radius=20, fg_color=frame_color)
login_frame.place(x=120, y=90)

# LOGO + TITLE
if logo_icon:
    logo_label = ctk.CTkLabel(login_frame, image=logo_icon, text="")
    logo_label.place(x=20, y=30)

Label_app = ctk.CTkLabel(login_frame, text="Speedy Rentals", text_color=text_color, font=( "Arial", 18, "bold"))
Label_app.place(x=80, y=40)

title_label = ctk.CTkLabel(login_frame, text="Log in", text_color=text_color,font=( "Arial", 30, "bold"))
title_label.place(x=190, y=100)

# USER ENTRY
if user_icon:
    user_icon_label = ctk.CTkLabel(login_frame, image=user_icon, text="")
    user_icon_label.place(x=70, y=180)

username_entry = ctk.CTkEntry(login_frame, placeholder_text="Enter your user id", width=320,
                          height=45, corner_radius=10)
username_entry.place(x=120, y=180)

# Auto-fill username if received from signup page
if len(sys.argv) > 1:
    username_entry.insert(0, sys.argv[1])


# PASSWORD ENTRY
if lock_icon:
    lock_icon_label = ctk.CTkLabel(login_frame, image=lock_icon, text="")
    lock_icon_label.place(x=70, y=250)

password_entry = ctk.CTkEntry(login_frame, placeholder_text="Enter your password here",
                              show="*", width=320, height=45, corner_radius=10)
password_entry.place(x=120, y=250)

# SHOW PASSWORD TOGGLE
def toggle_password():
    password_entry.configure(show="" if show_var.get() else "*")

show_var = tk.BooleanVar()
show_checkbox = ctk.CTkCheckBox(login_frame, text="Show Password", variable=show_var,
                                onvalue=True, offvalue=False, text_color=text_color,
                                fg_color=button_color, command=toggle_password)
show_checkbox.place(x=300, y=310)


#  LOGIN BUTTON
login_btn = ctk.CTkButton(login_frame, text="Login", fg_color=button_color,
                          text_color="white", hover_color=hover_color,
                          corner_radius=10, width=320, height=50,
                          command=on_login_click)
login_btn.place(x=120, y=360)

message_var = ctk.StringVar()
signin_form_message = ctk.CTkLabel(login_frame, text="", font=('SF Pro',11),
                                   textvariable=message_var, text_color="red")
signin_form_message.place(x=120, y=420)

# RIGHT SIDE IMAGE
if car_illustration:
    car_label = ctk.CTkLabel(login_window, image=car_illustration, text="")
    car_label.place(x=640, y=140)
else:
    ctk.CTkLabel(login_window, text="(Car image placeholder)", text_color="gray").place(x=700, y=300)

login_window.mainloop()
