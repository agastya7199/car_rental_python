import tkinter as tk
import customtkinter as ctk

try:
    from utils import resize_image
except Exception:
    resize_image = None

PAGE_BG      = "#F6FBFF"
PANEL_BG     = "#CFE9FF"
TEXT_DARK    = "#0F172A"
SHADOW_COLOR = "#B0BEC5"

PANEL_W = 520
PANEL_H = 430


def add_vehicle_page_content(parent_frame, page_color=PAGE_BG, on_confirm=None, on_cancel=None):
    # header (logo + brand)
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

    #  body
    body = ctk.CTkFrame(parent_frame, fg_color=page_color)
    body.pack(fill="both", expand=True)

    wrapper = ctk.CTkFrame(body, fg_color=page_color)
    wrapper.pack(expand=True, fill="both")

    # soft drop shadow 
    shadow = tk.Frame(wrapper, bg=SHADOW_COLOR, highlightthickness=0, width=PANEL_W, height=PANEL_H)
    shadow.place(relx=0.5, rely=0.5, anchor="center")

    # blue rounded panel 
    form_frame = ctk.CTkFrame(wrapper, fg_color=PANEL_BG, corner_radius=14, width=PANEL_W, height=PANEL_H)
    form_frame.place(relx=0.5, rely=0.5, anchor="center")

    # Title
    title_label = ctk.CTkLabel(form_frame, text="Vehicle Details", font=("Arial", 22, "bold"))
    title_label.place(x=180, y=18)

    # Fields 
    # Vehicle Type
    vtype_label = ctk.CTkLabel(form_frame, text="Vehicle Type", fg_color=PANEL_BG,
                               text_color="black", font=("Arial", 14))
    vtype_label.place(x=60, y=70)
    option_vtype = ctk.CTkOptionMenu(form_frame, values=["Truck", "Sedan", "SUV"], width=300, height=35)
    option_vtype.set("SUV")  # default selection
    option_vtype.place(x=200, y=66)


    # Model
    model_label = ctk.CTkLabel(form_frame, text="Model", fg_color=PANEL_BG,
                               text_color="black", font=("Arial", 14))
    model_label.place(x=60, y=120)
    entry_model = ctk.CTkEntry(form_frame, placeholder_text="e.g., Corolla", width=300, height=35)
    entry_model.place(x=200, y=116)

    # Year
    year_label = ctk.CTkLabel(form_frame, text="Year", fg_color=PANEL_BG,
                              text_color="black", font=("Arial", 14))
    year_label.place(x=60, y=170)
    entry_year = ctk.CTkEntry(form_frame, placeholder_text="2022", width=300, height=35)
    entry_year.place(x=200, y=166)

    # License Plate
    plate_label = ctk.CTkLabel(form_frame, text="License Plate", fg_color=PANEL_BG,
                               text_color="black", font=("Arial", 14))
    plate_label.place(x=60, y=220)
    entry_plate = ctk.CTkEntry(form_frame, placeholder_text="ABC-1234", width=300, height=35)
    entry_plate.place(x=200, y=216)

    # Daily Rate
    rate_label = ctk.CTkLabel(form_frame, text="Daily Rate", fg_color=PANEL_BG,
                              text_color="black", font=("Arial", 14))
    rate_label.place(x=60, y=270)
    entry_rate = ctk.CTkEntry(form_frame, placeholder_text="45.00", width=300, height=35)
    entry_rate.place(x=200, y=266)

    # Buttons 
    def confirm():
        vtype = option_vtype.get().strip()
        model = entry_model.get().strip()
        year = entry_year.get().strip()
        plate = entry_plate.get().strip()
        rate = entry_rate.get().strip()

    def cancel():
        option_vtype.delete(0, tk.END)
        entry_model.delete(0, tk.END)
        entry_year.delete(0, tk.END)
        entry_plate.delete(0, tk.END)
        entry_rate.delete(0, tk.END)
        

    btn_confirm = ctk.CTkButton(
        form_frame, text="Confirm", font=("Arial", 14),
        fg_color="#164085", hover_color="#48586D", text_color="white",
        command=confirm, width=120, height=35
    )
    btn_confirm.place(x=160, y=330)

    btn_cancel = ctk.CTkButton(
        form_frame, text="Cancel", font=("Arial", 14),
        fg_color="#164085", hover_color="#48586D", text_color="white",
        command=cancel, width=120, height=35
    )
    btn_cancel.place(x=300, y=330)



if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Add new vehicle")
    app.geometry("980x600")

    root = ctk.CTkFrame(app, fg_color=PAGE_BG)
    root.pack(fill="both", expand=True)

    def demo_confirm(data): print("CONFIRMED:", data)
    def demo_cancel(): print("CANCELLED")

    add_vehicle_page_content(root, on_confirm=demo_confirm, on_cancel=demo_cancel)
    app.mainloop()
