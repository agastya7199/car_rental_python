import tkinter as tk
import customtkinter as ctk
from datetime import datetime
from tkcalendar import DateEntry
from PIL import Image

PAGE_BG = "#F6FBFF"
HEADER_BAR = "#D7ECFF"
PANEL_BG = "#CFE9FF"
TEXT_DARK = "#0F172A"
BTN_PRIMARY = "#4a80c2"
BTN_PRIMARY_H = "#3366cc"
BORDER = "#93B5D1"

CONTENT_W, CONTENT_H = 850, 700
PANEL_W, PANEL_H = 480, 440

LOGO_ICON_PATH     = "images/Dashboard/Logo.png"
SEARCH_ICON_PATH   = "images/customer/search.png"


def _ctk_img(path, size):
    try:
        img = Image.open(path)
        return ctk.CTkImage(light_image=img, dark_image=img, size=size)
    except Exception:
        return None


def add_reservation_page_content(parent_frame, page_color=PAGE_BG):

    page = ctk.CTkFrame(parent_frame, fg_color=page_color, width=CONTENT_W, height=CONTENT_H)
    page.pack(fill="both", expand=True)

    #  Header
    header = ctk.CTkFrame(page, fg_color="white", corner_radius=0, height=60)
    header.pack(fill="x", side="top")

    logo = _ctk_img(LOGO_ICON_PATH, (36, 36))
    ctk.CTkLabel(header, image=logo, text="", width=36).place(x=16, y=12)
    ctk.CTkLabel(header, text="Speedy Rentals", font=("Arial", 20, "bold"),
                 text_color=TEXT_DARK).place(x=60, y=14)

    # top blue title bar
    title_bar = ctk.CTkFrame(page, fg_color=HEADER_BAR, corner_radius=0, height=60)
    title_bar.pack(fill="x", side="top")
    ctk.CTkLabel(title_bar, text="Schedule Vehicle Reservation",
                 text_color=TEXT_DARK, font=("Arial", 22, "bold")).place(relx=0.5, rely=0.5, anchor="center")

    body = ctk.CTkFrame(page, fg_color=PAGE_BG)
    body.pack(fill="both", expand=True)

    #  LEFT SEARCH 
    search_icon = _ctk_img(SEARCH_ICON_PATH, (22, 22))

    ctk.CTkLabel(body, text="Search Customer", font=("Arial", 13, "bold"),
                 text_color=TEXT_DARK).place(x=48, y=40)
    ctk.CTkLabel(body, text="Search Vehicle", font=("Arial", 13, "bold"),
                 text_color=TEXT_DARK).place(x=48, y=140)

    ent_search_customer = ctk.CTkEntry(body, width=180, height=36,
                                       fg_color="white", border_width=1, border_color=BORDER)
    ent_search_customer.place(x=48, y=68)
    ctk.CTkButton(body, image=search_icon, text="", width=36, height=36,
                  corner_radius=8, fg_color="#E2E8F0", hover_color="#CBD5E1").place(x=236, y=68)

    ent_search_vehicle = ctk.CTkEntry(body, width=180, height=36,
                                      fg_color="white", border_width=1, border_color=BORDER)
    ent_search_vehicle.place(x=48, y=168)
    ctk.CTkButton(body, image=search_icon, text="", width=36, height=36,
                  corner_radius=8, fg_color="#E2E8F0", hover_color="#CBD5E1").place(x=236, y=168)

    # RIGHT PANEL 
    panel = ctk.CTkFrame(body, fg_color=PANEL_BG, corner_radius=12, width=PANEL_W, height=PANEL_H)
    panel.place(x=CONTENT_W - PANEL_W - 40, y=30)

   
    def row(y, label_text):
        ctk.CTkLabel(panel, text=label_text, font=("Arial", 14, "bold"),
                     text_color=TEXT_DARK).place(x=24, y=y)

    entry_width = 230
    entry_x = 190

    ent_customer = ctk.CTkEntry(panel, width=entry_width, height=36, fg_color="white",
                                border_width=1, border_color=BORDER)
    ent_customer.insert(0, "John Doe")
    row(36, "Customer")
    ent_customer.place(x=entry_x, y=32)

    ent_vehicle = ctk.CTkEntry(panel, width=entry_width, height=36, fg_color="white",
                               border_width=1, border_color=BORDER)
    ent_vehicle.insert(0, "Ford Fusion")
    row(96, "Vehicle")
    ent_vehicle.place(x=entry_x, y=92)

    # Date Pickers 
    row(156, "Pick-up date")
    pickup_date = DateEntry(panel, width=20, font=("Arial", 12),
                            borderwidth=1, relief="solid",
                            background="#4a80c2", foreground="white",
                            date_pattern="mm/dd/yyyy")
    pickup_date.set_date(datetime(2025, 10, 25))
    pickup_date.place(x=entry_x, y=200, width=entry_width, height=40)

    row(216, "Drop-off date")
    dropoff_date = DateEntry(panel, width=20, font=("Arial", 12),
                             borderwidth=1, relief="solid",
                             background="#4a80c2", foreground="white",
                             date_pattern="mm/dd/yyyy")
    dropoff_date.set_date(datetime(2025, 10, 28))
    dropoff_date.place(x=entry_x, y=270, width=entry_width, height=40)

    # Total cost
    row(276, "Total Cost")
    ent_total = ctk.CTkEntry(panel, width=entry_width, height=36, fg_color="#E7E7E7",
                             border_width=1, border_color=BORDER)
    ent_total.insert(0, "$525")
    ent_total.configure(state="disabled")
    ent_total.place(x=entry_x, y=272)



    #  Buttons 
    ctk.CTkButton(panel, text="Confirm", width=120, height=40,
                  fg_color=BTN_PRIMARY, hover_color=BTN_PRIMARY_H,
                 ).place(x=120, y=PANEL_H - 70)

    ctk.CTkButton(panel, text="Cancel", width=120, height=40,
                  fg_color=BTN_PRIMARY, hover_color=BTN_PRIMARY_H,
                  command=lambda: [pickup_date.set_date(datetime.now()),
                                   dropoff_date.set_date(datetime.now()),
                                   ent_total.configure(state="normal"),
                                   ent_total.delete(0, tk.END),
                                   ent_total.insert(0, "$0"),
                                   ent_total.configure(state="disabled")]).place(x=260, y=PANEL_H - 70)


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    app = ctk.CTk()
    app.title("Schedule Vehicle Reservation")
    app.geometry("1000x720")

    root = ctk.CTkFrame(app, fg_color=PAGE_BG)
    root.pack(fill="both", expand=True)

    add_reservation_page_content(root)
    app.mainloop()
