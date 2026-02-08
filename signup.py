import customtkinter as ctk
import tkinter as tk
from utils import resize_image, create_employee,connect_to_database,authenticate_user
import subprocess,sys,re

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# MAIN WINDOW
signup_window = ctk.CTk()
signup_window.title("Signup")
signup_window.geometry("1100x700")
signup_window.resizable(False, False)
signup_window.configure(fg_color="white")

# COLORS & FONTS
frame_color = "#cce6ff"
button_color = "#164085"
hover_color = "#3366cc"
text_color = "black"

# IMAGES
try:
    car_illustration = resize_image((500, 420), "images/Login/Login_car.png")
except Exception as e:
    print("Image load error:", e)
    car_illustration = None


# Left SIDE IMAGE
if car_illustration:
    car_label = ctk.CTkLabel(signup_window, image=car_illustration, text="")
    car_label.place(x=100, y=140)
else:
    ctk.CTkLabel(signup_window, text="(Car image placeholder)", text_color="gray").place(x=700, y=300)


# Right SIDE FRAME
signup_frame = ctk.CTkFrame(signup_window, width=480, height=600, corner_radius=20, fg_color=frame_color)
signup_frame.place(x=540, y=50)

title_label = ctk.CTkLabel(signup_frame, text="Employee Signup", text_color=text_color,
                          font=( "Arial", 22, "bold"))
title_label.place(x=150, y=20)

error_label = ctk.CTkLabel(
    signup_frame, text="", text_color="red",
    font=ctk.CTkFont(size=14, weight="bold")
)
error_label.place(x=150, y=65)

   
def on_cancel_click():
    firstname_entry.delete(0, tk.END)
    lastname_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    confirm_password_entry.delete(0, tk.END)

def on_signup_click():
    # get inputs
    firstname = firstname_entry.get().strip()
    lastname  = lastname_entry.get().strip()
    email     = email_entry.get().strip()
    phone     = phone_entry.get().strip()
    username  = username_entry.get().strip()
    password  = password_entry.get()
    confirm_password = confirm_password_entry.get()

    # First & Last name: alphabets only
    if not firstname.isalpha():
        error_label.configure(text="First name should only contain alphabets!", text_color="red")
        return

    if not lastname.isalpha():
        error_label.configure(text="Last name should only contain alphabets!", text_color="red")
        return
    
    # No spaces allowed
    fields = [firstname, lastname, email, phone, username, password, confirm_password]
    if any(" " in f for f in fields):
        error_label.configure(text="Spaces are not allowed!")
        return

    # Email format
    if not re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
        error_label.configure(text="Enter a valid email!")
        return

    # Phone digits only
    if not phone.isdigit():
        error_label.configure(text="Phone number must contain only digits!")
        return
    
    # Phone length must be exactly 10
    if len(phone) < 10:
        error_label.configure(text="Phone number cannot be less than 10 digits!", text_color="red")
        return
    elif len(phone) > 10:
        error_label.configure(text="Phone number cannot be more than 10 digits!", text_color="red")
        return
    
     # Username length validation
    if len(username) < 6:
        error_label.configure(text="Username must be at least 6 characters!", text_color="red")
        return
    
    # Password match
    if password != confirm_password:
        error_label.configure(text="Passwords do not match!")
        return

    # Insert into DB
    try:
        success, msg = create_employee(firstname, lastname, email, phone, username, password)
    except Exception as e:
        error_label.configure(text=str(e))
        return

    if not success:
        error_label.configure(text=msg)
        return

    # Success
    error_label.configure(text="Signup successful!", text_color="green")

    # open login page with username
    subprocess.Popen([sys.executable, "Login.py", username])
    signup_window.destroy()

# Firstname
firstname_label = ctk.CTkLabel(signup_frame, text="First Name",font=( "Arial", 16))
firstname_label.place(x=70, y=100)

firstname_entry = ctk.CTkEntry(signup_frame, placeholder_text="John", width=200,
                          height=35, corner_radius=10)
firstname_entry.place(x=230, y=100)

# Lastname
lastname_label = ctk.CTkLabel(signup_frame, text="Last Name",font=( "Arial", 16))
lastname_label.place(x=70, y=150)

lastname_entry = ctk.CTkEntry(signup_frame, placeholder_text="Doe",
                               width=200, height=35, corner_radius=10)
lastname_entry.place(x=230, y=150)

# email
email_label = ctk.CTkLabel(signup_frame, text="Email",font=( "Arial", 16))
email_label.place(x=70, y=200)

email_entry = ctk.CTkEntry(signup_frame, placeholder_text="johndoe@gmail.com",
                               width=200, height=35, corner_radius=10)
email_entry.place(x=230, y=200)

# phone
phone_label = ctk.CTkLabel(signup_frame, text="Phone Number",font=( "Arial", 16))
phone_label.place(x=70, y=250)

phone_entry = ctk.CTkEntry(signup_frame, placeholder_text="999-9999-999",
                               width=200, height=35, corner_radius=10)
phone_entry.place(x=230, y=250)

# username
username_label = ctk.CTkLabel(signup_frame, text="User Name",font=( "Arial", 16))
username_label.place(x=70, y=300)

username_entry = ctk.CTkEntry(signup_frame, placeholder_text="john@doe",
                               width=200, height=35, corner_radius=10)
username_entry.place(x=230, y=300)

# password
password_label = ctk.CTkLabel(signup_frame, text="Password",font=( "Arial", 16))
password_label.place(x=70, y=350)

password_entry = ctk.CTkEntry(signup_frame, placeholder_text="Enter your password",
                               width=200, height=35, corner_radius=10,show = "*")
password_entry.place(x=230, y=350)

# confirm password
confirm_password_label = ctk.CTkLabel(signup_frame, text="Confirm Password",font=( "Arial", 16))
confirm_password_label.place(x=70, y=400)

confirm_password_entry = ctk.CTkEntry(signup_frame, placeholder_text="Confirm Password",
                               width=200, height=35, corner_radius=10,show = "*")
confirm_password_entry.place(x=230, y=400)

def toggle_password():
    if show_var.get():
        password_entry.configure(show="")
        confirm_password_entry.configure(show="")
    else:
        password_entry.configure(show="*")
        confirm_password_entry.configure(show="*")

# show password 
show_var = tk.BooleanVar()
show_checkbox = ctk.CTkCheckBox(signup_frame, text="Show Password", variable=show_var,
                                onvalue=True, offvalue=False, text_color=text_color,
                                fg_color=button_color,command=toggle_password)
show_checkbox.place(x=230, y=450)

def check_fields(event):
    if (firstname_entry.get().strip() and
        lastname_entry.get().strip() and
        email_entry.get().strip() and
        phone_entry.get().strip() and
        username_entry.get().strip() and
        password_entry.get().strip() and
        confirm_password_entry.get().strip()):
        
        signup_btn.configure(state="normal")
    else:
        signup_btn.configure(state="disabled")


firstname_entry.bind("<KeyRelease>", check_fields)
lastname_entry.bind("<KeyRelease>", check_fields)
email_entry.bind("<KeyRelease>", check_fields)
phone_entry.bind("<KeyRelease>", check_fields)
username_entry.bind("<KeyRelease>", check_fields)
password_entry.bind("<KeyRelease>", check_fields)
confirm_password_entry.bind("<KeyRelease>", check_fields)

def update_cursor(event):
    if signup_btn.cget("state") == "disabled":
        signup_btn.configure(cursor="no")  # 
    else:
        signup_btn.configure(cursor="hand2")  


#  signup BUTTON
signup_btn = ctk.CTkButton(signup_frame,text="Confirm", fg_color=button_color,
                          text_color="white", hover_color=hover_color,
                          corner_radius=10, width=100, height=50, command=on_signup_click,state="disabled" )
signup_btn.place(x=100, y=500)

# change cursor based on disabled/ enable state
signup_btn.bind("<Enter>", update_cursor)
signup_btn.bind("<Motion>", update_cursor)

cancel_btn = ctk.CTkButton(signup_frame,text="Cancel", fg_color=button_color,
                          text_color="white", hover_color=hover_color,
                          corner_radius=10, width=100, height=50,command=on_cancel_click)
cancel_btn.place(x=300, y=500)

signup_window.mainloop()