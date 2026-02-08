import sys
import subprocess
import customtkinter as ctk

# Colors / constants
PAGE_BG = "white"
PANEL_BG = "#D6EBFF"
CARD_BG  = "#EAF5FB"
TEXT_DARK = "#0F172A"
BORDER = "#9EC1E8"


def dashboard_page_content(parent_frame, page_color=PAGE_BG):
    
    for w in parent_frame.winfo_children():
        w.destroy()

    root = ctk.CTkFrame(parent_frame, fg_color=page_color, width=850, height=700)
    root.pack(fill="both", expand=True)

    ctk.CTkLabel(root, text="Dashboard", font=("Arial", 24, "bold"),
                 text_color=TEXT_DARK).place(x=18, y=12)

    # metric card 
    def metric_card(title_txt, value_txt, x, y):
        card = ctk.CTkFrame(root, fg_color=CARD_BG, width=260, height=120,
                            corner_radius=12, border_width=1, border_color=BORDER)
        card.place(x=x, y=y)
        ctk.CTkLabel(card, text=title_txt, font=("Arial", 16, "bold"),
                     text_color=TEXT_DARK).place(relx=0.5, y=28, anchor="center")
        ctk.CTkLabel(card, text=value_txt, font=("Arial", 22, "bold"),
                     text_color=TEXT_DARK).place(relx=0.5, y=78, anchor="center")

    metric_card("Available Vehicles", "8", 48, 76)
    metric_card("Overdue Rentals", "2", 48, 218)
    metric_card("Active Rentals", "10", 48, 360)
    metric_card("Total Revenue", "$12,000", 48, 502)

    # Quick actions panel
    quick_panel = ctk.CTkFrame(root, fg_color=PANEL_BG, corner_radius=14, width=360, height=420)
    quick_panel.place(x=430, y=76)

    ctk.CTkLabel(quick_panel, text="Quick Actions", text_color=TEXT_DARK,
                 font=("Arial", 18, "bold")).place(x=18, y=14)

    def quick_btn(master, text, y, command=None):
        btn = ctk.CTkButton(master, text=text, width=310, height=60, corner_radius=10,
                            fg_color="white", text_color=TEXT_DARK, hover_color="#ECF3F9",
                            border_width=1, border_color=BORDER, command=command)
        btn.place(x=24, y=y)
        return btn

    # buttons
    quick_btn(quick_panel, "Add new vehicle", 70,
          command=lambda: subprocess.Popen([sys.executable, "add_vehicle.py"]))

    quick_btn(quick_panel, "Register new customer", 160,
          command=lambda: subprocess.Popen([sys.executable, "add_customer.py"]))

    quick_btn(quick_panel, "Create new reservation", 250)
        #   command=lambda: subprocess.Popen([sys.executable, "add_reservation.py"]))


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.geometry("1100x760")
    app.title("Dashboard")

    container = ctk.CTkFrame(app, fg_color=PAGE_BG)
    container.pack(fill="both", expand=True)

    dashboard_page_content(container)

    app.mainloop()
