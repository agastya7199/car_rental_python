import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox
from utils import create_customer
import re

try:
    from utils import resize_image
except Exception:
    resize_image = None

PAGE_BG      = "#F6FBFF"
PANEL_BG     = "#CFE9FF"
TEXT_DARK    = "#0F172A"
BORDER_COLOR = "#93B5D1"
SHADOW_COLOR = "#B0BEC5"

PANEL_W = 520
PANEL_H = 500   


def add_customer_page_content(parent_frame, page_color=PAGE_BG):

    # Header (logo + brand)
    header = ctk.CTkFrame(parent_frame, height=60, fg_color="white", corner_radius=0)
    header.pack(side="top", fill="x")

    header_left = ctk.CTkFrame(header, fg_color="white")
    header_left.pack(side="left", padx=16, pady=8)

    logo_img = None
    if resize_image:
        try:
            logo_img = resize_image((36, 36), "images/Login/Logo.png")
        except Exception:
            logo_img = None

    ctk.CTkLabel(header_left, image=logo_img, text="", width=36).pack(side="left", padx=(0, 8))
    ctk.CTkLabel(header_left, text="Speedy Rentals", font=("Arial", 20, "bold"),
                 text_color=TEXT_DARK).pack(side="left")

    # Body 
    body = ctk.CTkFrame(parent_frame, fg_color=page_color)
    body.pack(fill="both", expand=True)

    wrapper = ctk.CTkFrame(body, fg_color=page_color)
    wrapper.pack(expand=True, fill="both")

   
    shadow = tk.Frame(wrapper, bg=SHADOW_COLOR, highlightthickness=0, width=PANEL_W, height=PANEL_H)
    shadow.place(relx=0.5, rely=0.5, anchor="center")

   
    panel = ctk.CTkFrame(wrapper, fg_color=PANEL_BG, corner_radius=14,
                         width=PANEL_W, height=PANEL_H, border_width=1, border_color=BORDER_COLOR)
    panel.place(relx=0.5, rely=0.5, anchor="center")

    # Title 
    ctk.CTkLabel(panel, text="Customer Details", font=("Arial", 22, "bold"),
                 text_color=TEXT_DARK).place(x=170, y=18)

    #  Validation message
    message_var = tk.StringVar(value="")
    ctk.CTkLabel(panel, textvariable=message_var, text_color="red",
                 font=("Arial", 12)).place(x=190, y=50)

    error_label = ctk.CTkLabel(
        panel, text="", text_color="red",
    font=ctk.CTkFont(size=14, weight="bold")
    )
    error_label.place(x=150, y=65)

    # Form fields
    # First Name
    ctk.CTkLabel(panel, text="First Name", font=("Arial", 14), text_color="black").place(x=60, y=80)
    entry_first = ctk.CTkEntry(panel, placeholder_text="John", width=300, height=35)
    entry_first.place(x=200, y=76)

    # Last Name
    ctk.CTkLabel(panel, text="Last Name", font=("Arial", 14), text_color="black").place(x=60, y=125)
    entry_last = ctk.CTkEntry(panel, placeholder_text="Doe", width=300, height=35)
    entry_last.place(x=200, y=121)

    # Email
    ctk.CTkLabel(panel, text="Email", font=("Arial", 14), text_color="black").place(x=60, y=170)
    entry_email = ctk.CTkEntry(panel, placeholder_text="john@gmail.com", width=300, height=35)
    entry_email.place(x=200, y=166)

    # Phone
    ctk.CTkLabel(panel, text="Phone Number", font=("Arial", 14), text_color="black").place(x=60, y=215)
    entry_phone = ctk.CTkEntry(panel, placeholder_text="999-888-7777", width=300, height=35)
    entry_phone.place(x=200, y=211)

    # Street
    ctk.CTkLabel(panel, text="Street", font=("Arial", 14), text_color="black").place(x=60, y=260)
    entry_street = ctk.CTkEntry(panel, placeholder_text="123 Main St", width=300, height=35)
    entry_street.place(x=200, y=256)

    # City
    ctk.CTkLabel(panel, text="City", font=("Arial", 14), text_color="black").place(x=60, y=305)
    entry_city = ctk.CTkEntry(panel, placeholder_text="Springfield", width=160, height=35)
    entry_city.place(x=200, y=301)

    # State
    ctk.CTkLabel(panel, text="State", font=("Arial", 14), text_color="black").place(x=370, y=305)
    entry_state = ctk.CTkEntry(panel, placeholder_text="MI", width=70, height=35)
    entry_state.place(x=430, y=301)

    # Zip
    ctk.CTkLabel(panel, text="Zip Code", font=("Arial", 14), text_color="black").place(x=60, y=350)
    entry_zip = ctk.CTkEntry(panel, placeholder_text="48858", width=120, height=35)
    entry_zip.place(x=200, y=346)

    # Actions
    def clear():
        entry_first.delete(0, tk.END)
        entry_last.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
        entry_street.delete(0, tk.END)
        entry_city.delete(0, tk.END)
        entry_state.delete(0, tk.END)
        entry_zip.delete(0, tk.END)
        message_var.set("")

    def confirm():
        first = entry_first.get().strip()
        last  = entry_last.get().strip()
        email = entry_email.get().strip()
        phone = entry_phone.get().strip()
        street= entry_street.get().strip()
        city  = entry_city.get().strip()
        state = entry_state.get().strip()
        zipcd = entry_zip.get().strip()

        # validations
        # empty field check
        if not all([first, last, email, phone, street, city, state, zipcd]):
            message_var.set("All fields are required.")
            return

        # First and Last must be alphabets only
        if not re.fullmatch(r"[A-Za-z]+", first):
            message_var.set("First name must contain only letters.")
            return
        
        if not re.fullmatch(r"[A-Za-z]+", last):
            message_var.set("Last name must contain only letters.")
            return

        # Email format check
        if "@" not in email or "." not in email:
            message_var.set("Enter a valid email address.")
            return

        # Phone number must be exactly 10 digits
        if not phone.isdigit():
            message_var.set("Phone number must be numeric.")
            return
        if len(phone) != 10:
            message_var.set("Phone number must be 10 digits.")
            return

        # Zip code must be only numbers (6 digits)
        if not zipcd.isdigit():
            message_var.set("Zip code must be numeric.")
            return
        if len(zipcd) != 6:
            message_var.set("Zip code must be 6 digits.")
            return


        # Insert into DB
        try:
            success, msg = create_customer(first, last,email,phone,street,city,state,zipcd)
        except Exception as e:
            error_label.configure(text=str(e))
        
        messagebox.showinfo("Success", msg)
        parent_frame.winfo_toplevel().destroy()

    # Buttons 
    btn_confirm = ctk.CTkButton(
        panel, text="Confirm", font=("Arial", 14),
        fg_color="#164085", hover_color="#48586D", text_color="white",
        command=confirm, width=120, height=35
    )
    btn_confirm.place(x=160, y=430)

    btn_cancel = ctk.CTkButton(
        panel, text="Cancel", font=("Arial", 14),
        fg_color="#164085", hover_color="#48586D", text_color="white",
        command=clear, width=120, height=35
    )
    btn_cancel.place(x=300, y=430)



if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Add Customer")
    app.geometry("980x640")

    root = ctk.CTkFrame(app, fg_color=PAGE_BG)
    root.pack(fill="both", expand=True)

    add_customer_page_content(root)
    app.mainloop()
