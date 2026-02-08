import tkinter as tk
import customtkinter as ctk
from PIL import Image


from add_vehicle import add_vehicle_page_content


PAGE_BACKGROUND = "#F6FBFF"
HEADER_BACKGROUND = "#DFEBF3"
TEXT_PRIMARY = "#0F172A"
BUTTON_PRIMARY = "#4a80c2"
BUTTON_PRIMARY_HOVER = "#3366cc"
BUTTON_SECONDARY = "#E2E8F0"
BUTTON_SECONDARY_HOVER = "#CBD5E1"
BORDER_COLOR = "#93B5D1"

CONTENT_WIDTH = 850
CONTENT_HEIGHT = 700
PAGE_MARGIN = 20

# ICON PATHS
LOGO_ICON_PATH   = "images/Dashboard/Vehicles.png"
SEARCH_ICON_PATH = "images/customer/search.png"   
EDIT_ICON_PATH   = "images/customer/edit.png"    


DEMO_VEHICLES = [
    {"vehicle_name": "Honda Accord", "year": "2022", "vehicle_type": "Sedan", "license_plate": "ABC-123", "daily_rate": "$100"},
    {"vehicle_name": "Ford Escape",  "year": "2024", "vehicle_type": "SUV",   "license_plate": "EFG-698", "daily_rate": "$70"},
    {"vehicle_name": "Ford 150",     "year": "2021", "vehicle_type": "Truck", "license_plate": "JKL-526", "daily_rate": "$200"},
]


def load_ctk_image(path: str, size=(26, 26)):
    """Load image as CTkImage (for proper HiDPI scaling)."""
    try:
        img = Image.open(path)
        return ctk.CTkImage(light_image=img, dark_image=img, size=size)
    except Exception:
        return None


def vehicles_list_page_content(parent_frame, page_color=PAGE_BACKGROUND):
    """Vehicles list page UI layout."""
    page_frame = ctk.CTkFrame(parent_frame, fg_color=page_color, width=CONTENT_WIDTH, height=CONTENT_HEIGHT)
    page_frame.pack(fill="both", expand=True)

    # Header Row 
    logo_image = load_ctk_image(LOGO_ICON_PATH, size=(26, 26))
    ctk.CTkLabel(page_frame, image=logo_image, text="").place(x=PAGE_MARGIN - 4, y=14)

    title_label = ctk.CTkLabel(page_frame, text="Vehicles", font=("Arial", 24, "bold"), text_color=TEXT_PRIMARY)
    title_label.place(x=PAGE_MARGIN + 28, y=12)

    # Add New Vehicle button 
    def open_add_vehicle_page():
        for widget in parent_frame.winfo_children():
            widget.destroy()
        add_vehicle_page_content(parent_frame, page_color=page_color)



    add_vehicle_button = ctk.CTkButton(
        page_frame,
        text="+ Add New Vehicle",
        width=160,
        height=36,
        corner_radius=10,
        fg_color=BUTTON_PRIMARY,
        hover_color=BUTTON_PRIMARY_HOVER,
        text_color="white",
        command=open_add_vehicle_page
    )
    add_vehicle_button.place(x=CONTENT_WIDTH - PAGE_MARGIN - 170, y=12)

    # Search Bar
    search_by_frame = ctk.CTkFrame(page_frame, fg_color=HEADER_BACKGROUND, corner_radius=8, width=120, height=36)
    search_by_frame.place(x=PAGE_MARGIN, y=65)
    ctk.CTkLabel(search_by_frame, text="Search by", font=("Arial", 13, "bold"),
                 text_color=TEXT_PRIMARY).place(relx=0.5, rely=0.5, anchor="center")

    search_type = tk.StringVar(value="Vehicle Type")
    search_type_dropdown = ctk.CTkComboBox(
        page_frame,
        variable=search_type,
        values=["Vehicle Type", "Vehicle Name"],
        width=150,
        height=36,
        corner_radius=8,
        fg_color="white",
        border_width=1,
        border_color=BORDER_COLOR,
        button_color="white",
        button_hover_color=BUTTON_SECONDARY,
    )
    search_type_dropdown.place(x=PAGE_MARGIN + 130, y=65)

    search_query = tk.StringVar()
    search_entry = ctk.CTkEntry(
        page_frame,
        textvariable=search_query,
        placeholder_text="Enter search term",
        width=240,
        height=36,
        corner_radius=8,
        fg_color="white",
        border_width=1,
        border_color=BORDER_COLOR,
    )
    search_entry.place(x=PAGE_MARGIN + 300, y=65)

  
    search_icon = load_ctk_image(SEARCH_ICON_PATH, size=(22, 22))
    search_button = ctk.CTkButton(
        page_frame,
        image=search_icon,
        text="",
        width=40,
        height=36,
        corner_radius=8,
        fg_color=BUTTON_SECONDARY,
        hover_color=BUTTON_PRIMARY_HOVER,
    )
    search_button.place(x=PAGE_MARGIN + 550, y=65)

    show_all_button = ctk.CTkButton(
        page_frame,
        text="Show all",
        width=100,
        height=36,
        corner_radius=8,
        fg_color=BUTTON_SECONDARY,
        hover_color=BUTTON_SECONDARY_HOVER,
        text_color=TEXT_PRIMARY,
    )
    show_all_button.place(x=PAGE_MARGIN + 600, y=65)

    # Table Header
    table_width = CONTENT_WIDTH - (PAGE_MARGIN * 2)
    table_header = ctk.CTkFrame(page_frame, fg_color=HEADER_BACKGROUND, corner_radius=10, width=table_width, height=36)
    table_header.place(x=PAGE_MARGIN, y=120)

    columns = [
        ("Vehicle", 200),
        ("Year", 70),
        ("Type", 100),
        ("License Plate", 140),
        ("Daily Rate", 100),
        ("Action", 80),
        ("Availability", 110),
    ]

    current_x = 10
    for column_title, width in columns:
        ctk.CTkLabel(table_header, text=column_title, font=("Arial", 12, "bold"),
                     text_color=TEXT_PRIMARY).place(x=current_x, y=8)
        current_x += width

    # Scrollable Table
    table_height = CONTENT_HEIGHT - 200
    table_frame = ctk.CTkScrollableFrame(page_frame, fg_color=page_color, corner_radius=0,
                                         width=table_width, height=table_height)
    table_frame.place(x=PAGE_MARGIN, y=160)

    edit_icon = load_ctk_image(EDIT_ICON_PATH, size=(20, 20))

    def render_vehicle_rows(vehicle_data):
        """Populate the table with vehicle rows."""
        for widget in table_frame.winfo_children():
            widget.destroy()

        for vehicle in vehicle_data:
            row_frame = ctk.CTkFrame(table_frame, fg_color="white", corner_radius=10, width=table_width, height=44)
            row_frame.pack(fill="x", pady=6)
            row_frame.pack_propagate(False)

            cell_x = 10
            for key, width in [
                ("vehicle_name", 200),
                ("year", 70),
                ("vehicle_type", 100),
                ("license_plate", 140),
                ("daily_rate", 100),
            ]:
                ctk.CTkLabel(row_frame, text=vehicle[key], font=("Arial", 12), text_color=TEXT_PRIMARY).place(x=cell_x, y=10)
                cell_x += width

            # Edit button with image icon
            ctk.CTkButton(
                row_frame,
                image=edit_icon,
                text="",
                width=30,
                height=28,
                corner_radius=6,
                fg_color=BUTTON_SECONDARY,
                hover_color=BUTTON_SECONDARY_HOVER,
                # command=lambda v=vehicle: on_edit_vehicle(v)  # hook here if needed
            ).place(x=cell_x + 10, y=8)

            # See Dates button
            ctk.CTkButton(
                row_frame,
                text="See Dates",
                width=90,
                height=28,
                corner_radius=20,
                fg_color=BUTTON_PRIMARY,
                hover_color=BUTTON_PRIMARY_HOVER,
                text_color="white",
            ).place(x=cell_x + 60, y=8)

    render_vehicle_rows(DEMO_VEHICLES)






if __name__ == "__main__":
    ctk.set_appearance_mode("light")

    app = ctk.CTk()
    app.title("Vehicles")
    app.geometry("1000x720")

    host = ctk.CTkFrame(app, fg_color=PAGE_BACKGROUND)
    host.pack(fill="both", expand=True)

    vehicles_list_page_content(host, page_color=PAGE_BACKGROUND)
    app.mainloop()
