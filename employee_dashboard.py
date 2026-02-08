import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox
import subprocess

#  PAGES 
from dashboard_screen import dashboard_page_content 
from customers_list import customers_list_page_content
from vehicle import vehicles_list_page_content
# from reservation import reservations_list_page_content
from report import report_page_content



from utils import resize_image


# Window 
menu_window = tk.Tk()
menu_window.geometry("1100x700")
menu_window.resizable(False, False)
menu_window.title("Speedy Rentals")


system_color = menu_window.cget("bg")
menu_bar_color = "#D7ECFF"          
indicator_height = 30
indicator_width = 6
indicator_bar_color = "#1E0962"
dashboard_menu_label_color = "#334155"
page_background_color = "white"
menu_item_font = ("Arial", 14)
active_font = ("Arial", 14, "bold")

# Images 
app_icon             = resize_image((40, 40), "images/Dashboard/Logo.png")

dashboard_solid_img  = resize_image((25, 25), "images/Dashboard/Home_Dashboard.png")
dashboard_light_img  = resize_image((25, 25), "images/Dashboard/Home_Dashboard.png") 

customers_solid_img  = resize_image((20, 20), "images/Dashboard/People_Customer.png")
customers_light_img  = resize_image((20, 20), "images/Dashboard/People_Customer.png")

vehicles_solid_img   = resize_image((20, 20), "images/Dashboard/Vehicles.png")
vehicles_light_img   = resize_image((20, 20), "images/Dashboard/Vehicles.png")

reserv_solid_img     = resize_image((20, 20), "images/Dashboard/Reservation.png")
reserv_light_img     = resize_image((20, 20), "images/Dashboard/Reservation.png")

payment_solid_img    = resize_image((20, 20), "images/Dashboard/Payment.png")
payment_light_img    = resize_image((20, 20), "images/Dashboard/Payment.png")

report_solid_img     = resize_image((20, 20), "images/Dashboard/Reports.png")
report_light_img     = resize_image((20, 20), "images/Dashboard/Reports.png")


account_icon         = resize_image((20, 20), "images/Dashboard/Logo.png")


# Switch logic
def switch_indication(page, indicator_lb=None, indicator_image=None, image=None,
                      indicator_bar=None, account_indicator_lb=None):
    # reset all
    dashboard_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    dashboard_image.config(image=dashboard_light_img)
    dashboard_image_indicator.config(bg=menu_bar_color)

    customers_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    customers_image.config(image=customers_light_img)
    customers_image_indicator.config(bg=menu_bar_color)

    vehicles_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    vehicles_image.config(image=vehicles_light_img)
    vehicles_image_indicator.config(bg=menu_bar_color)

    reservations_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    reservations_image.config(image=reserv_light_img)
    reservations_image_indicator.config(bg=menu_bar_color)

    payments_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    payments_image.config(image=payment_light_img)
    payments_image_indicator.config(bg=menu_bar_color)

    reports_label.config(font=menu_item_font, fg=dashboard_menu_label_color)
    reports_image.config(image=report_light_img)
    reports_image_indicator.config(bg=menu_bar_color)

    # set active for the clicked one
    if indicator_lb:
        indicator_lb.config(font=active_font, fg="black")
    if indicator_image and image:
        indicator_image.config(image=image)
    if indicator_bar:
        indicator_bar.config(bg=indicator_bar_color)
    if account_indicator_lb:
        account_indicator_lb.config(fg="#6A0032", font=("SF Pro", 12, "bold"))

    # swap content
    for child in page_frame.winfo_children():
        child.destroy()
    page()


def logout(_event=None):
    if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
        menu_window.destroy()
        # Change to your actual login file if different
        subprocess.Popen(["python", "rentals_login.py"])


# Page wrappers 
def dashboard_page():
    menu_window.title("Employee_Dashboard")
    f = tk.Frame(page_frame, bg=page_background_color)
    f.pack(fill=tk.BOTH, expand=True)
    dashboard_page_content(f, page_color=page_background_color)

def customers_page():
    menu_window.title("Customers")
    f = tk.Frame(page_frame, bg=page_background_color)
    f.pack(fill=tk.BOTH, expand=True)
    customers_list_page_content(f, page_background_color)

def vehicles_page():
    menu_window.title("Vehicles")
    f = tk.Frame(page_frame, bg=page_background_color)
    f.pack(fill=tk.BOTH, expand=True)
    vehicles_list_page_content(f, page_background_color)

# def reservations_page():
#     menu_window.title("Reservations")
#     f = tk.Frame(page_frame, bg=page_background_color)
#     f.pack(fill=tk.BOTH, expand=True)
#     reservations_list_page_content(f, page_background_color)

def payments_page():
    menu_window.title("Payments")
    f = tk.Frame(page_frame, bg=page_background_color)
    f.pack(fill=tk.BOTH, expand=True)
    tk.Label(f, text="Payments", font=("SF Pro", 18, "bold"), bg=page_background_color).pack(pady=24)

def reports_page():
    menu_window.title("Reports")
    f = tk.Frame(page_frame, bg=page_background_color)
    f.pack(fill=tk.BOTH, expand=True)
    report_page_content(f, page_background_color)



# Content frame
page_frame = ctk.CTkFrame(menu_window, width=850, height=700)
page_frame.pack_propagate(False)
page_frame.place(x=250, y=0)

# show dashboard first
dashboard_page()

# Sidebar
menu_bar_frame = tk.Frame(menu_window, background=menu_bar_color, width=250, height=700)
menu_bar_frame.pack_propagate(False)
menu_bar_frame.place(x=0, y=0)

# Brand
app_image = tk.Label(menu_bar_frame, image=app_icon, bg=menu_bar_color)
app_image.place(x=10, y=10)

app_name = tk.Label(menu_bar_frame, text="Speedy Rentals", font=("SF Pro", 13), bg=menu_bar_color)
app_name.place(x=60, y=20)


# Menu rows 
# Dashboard
dashboard_image = tk.Label(menu_bar_frame, image=dashboard_solid_img, bg=menu_bar_color, bd=0)
dashboard_image.place(x=30, y=100)
dashboard_image_indicator = tk.Label(menu_bar_frame, bg=indicator_bar_color)
dashboard_image_indicator.place(x=0, y=97, height=indicator_height, width=indicator_width)
dashboard_label = tk.Label(menu_bar_frame, text="Dashboard", bg=menu_bar_color, fg="black",
                           font=active_font, anchor=tk.W)
dashboard_label.place(x=65, y=100)
dashboard_image.bind("<Button-1>", lambda e: switch_indication(
    page=dashboard_page, indicator_lb=dashboard_label,
    indicator_image=dashboard_image, image=dashboard_solid_img,
    indicator_bar=dashboard_image_indicator))
dashboard_label.bind("<Button-1>", lambda e: switch_indication(
    page=dashboard_page, indicator_lb=dashboard_label,
    indicator_image=dashboard_image, image=dashboard_solid_img,
    indicator_bar=dashboard_image_indicator))

# Customers
customers_image = tk.Label(menu_bar_frame, image=customers_light_img, bg=menu_bar_color)
customers_image.place(x=30, y=140)
customers_label = tk.Label(menu_bar_frame, text="Customers", bg=menu_bar_color,
                           fg=dashboard_menu_label_color, font=menu_item_font, anchor=tk.W)
customers_label.place(x=65, y=135, height=40)
customers_image_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
customers_image_indicator.place(x=0, y=137, height=indicator_height, width=indicator_width)
customers_label.bind("<Button-1>", lambda e: switch_indication(
    page=customers_page, indicator_lb=customers_label, indicator_image=customers_image,
    image=customers_solid_img, indicator_bar=customers_image_indicator))
customers_image.bind("<Button-1>", lambda e: switch_indication(
    page=customers_page, indicator_lb=customers_label, indicator_image=customers_image,
    image=customers_solid_img, indicator_bar=customers_image_indicator))

# Vehicles
vehicles_image = tk.Label(menu_bar_frame, image=vehicles_light_img, bg=menu_bar_color)
vehicles_image.place(x=30, y=180)
vehicles_label = tk.Label(menu_bar_frame, text="Vehicles", bg=menu_bar_color,
                          fg=dashboard_menu_label_color, font=menu_item_font, anchor=tk.W)
vehicles_label.place(x=65, y=175, height=40)
vehicles_image_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
vehicles_image_indicator.place(x=0, y=177, height=indicator_height, width=indicator_width)
vehicles_label.bind("<Button-1>", lambda e: switch_indication(
    page=vehicles_page, indicator_lb=vehicles_label, indicator_image=vehicles_image,
    image=vehicles_solid_img, indicator_bar=vehicles_image_indicator))
vehicles_image.bind("<Button-1>", lambda e: switch_indication(
    page=vehicles_page, indicator_lb=vehicles_label, indicator_image=vehicles_image,
    image=vehicles_solid_img, indicator_bar=vehicles_image_indicator))

# Reservations
reservations_image = tk.Label(menu_bar_frame, image=reserv_light_img, bg=menu_bar_color)
reservations_image.place(x=30, y=220)
reservations_label = tk.Label(menu_bar_frame, text="Reservations", bg=menu_bar_color,
                              fg=dashboard_menu_label_color, font=menu_item_font, anchor=tk.W)
reservations_label.place(x=65, y=215, height=40)
reservations_image_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
reservations_image_indicator.place(x=0, y=217, height=indicator_height, width=indicator_width)
# reservations_label.bind("<Button-1>", lambda e: switch_indication(
#     page=reservations_page, indicator_lb=reservations_label, indicator_image=reservations_image,
#     image=reserv_solid_img, indicator_bar=reservations_image_indicator))
# reservations_image.bind("<Button-1>", lambda e: switch_indication(
#     page=reservations_page, indicator_lb=reservations_label, indicator_image=reservations_image,
#     image=reserv_solid_img, indicator_bar=reservations_image_indicator))

# Payments
payments_image = tk.Label(menu_bar_frame, image=payment_light_img, bg=menu_bar_color)
payments_image.place(x=30, y=260)
payments_label = tk.Label(menu_bar_frame, text="Payments", bg=menu_bar_color,
                          fg=dashboard_menu_label_color, font=menu_item_font, anchor=tk.W)
payments_label.place(x=65, y=255, height=40)
payments_image_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
payments_image_indicator.place(x=0, y=257, height=indicator_height, width=indicator_width)
payments_label.bind("<Button-1>", lambda e: switch_indication(
    page=payments_page, indicator_lb=payments_label, indicator_image=payments_image,
    image=payment_solid_img, indicator_bar=payments_image_indicator))
payments_image.bind("<Button-1>", lambda e: switch_indication(
    page=payments_page, indicator_lb=payments_label, indicator_image=payments_image,
    image=payment_solid_img, indicator_bar=payments_image_indicator))

# Reports
reports_image = tk.Label(menu_bar_frame, image=report_light_img, bg=menu_bar_color)
reports_image.place(x=30, y=300)
reports_label = tk.Label(menu_bar_frame, text="Reports", bg=menu_bar_color,
                         fg=dashboard_menu_label_color, font=menu_item_font, anchor=tk.W)
reports_label.place(x=65, y=295, height=40)
reports_image_indicator = tk.Label(menu_bar_frame, bg=menu_bar_color)
reports_image_indicator.place(x=0, y=297, height=indicator_height, width=indicator_width)
reports_label.bind("<Button-1>", lambda e: switch_indication(
    page=reports_page, indicator_lb=reports_label, indicator_image=reports_image,
    image=report_solid_img, indicator_bar=reports_image_indicator))
reports_image.bind("<Button-1>", lambda e: switch_indication(
    page=reports_page, indicator_lb=reports_label, indicator_image=reports_image,
    image=report_solid_img, indicator_bar=reports_image_indicator))





menu_bar_frame.configure(width=250)

menu_window.mainloop()
