import tkinter as tk
import customtkinter as ctk
from PIL import Image

try:
    from add_customer import add_customer_page_content
except Exception:
    add_customer_page_content = None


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
PEOPLE_ICON_PATH = "images/Dashboard/People_Customer.png"
SEARCH_ICON_PATH = "images/customer/search.png"   
EDIT_ICON_PATH   = "images/customer/edit.png"    


def load_ctk_image(path: str, size=(26, 26)):
    """Safely load an image into CTkImage (scales correctly on HiDPI)."""
    try:
        img = Image.open(path)
        return ctk.CTkImage(light_image=img, dark_image=img, size=size)
    except Exception:
        return None


def customers_list_page_content(parent_frame, page_color=PAGE_BACKGROUND):
    page = ctk.CTkFrame(parent_frame, fg_color=page_color, width=CONTENT_WIDTH, height=CONTENT_HEIGHT)
    page.pack(fill="both", expand=True)

    # HEADER
    icon_people = load_ctk_image(PEOPLE_ICON_PATH, (26, 26))
    ctk.CTkLabel(page, image=icon_people, text="").place(x=PAGE_MARGIN, y=16)
    ctk.CTkLabel(page, text="Customers", font=("Arial", 24, "bold"),
                 text_color=TEXT_PRIMARY).place(x=PAGE_MARGIN + 30, y=14)

    def open_add_customer_page():
        if add_customer_page_content:
            for w in parent_frame.winfo_children():
                w.destroy()
            add_customer_page_content(parent_frame, page_color)
        else:
            print(" add_customer_page_content not found")

    add_customer_btn = ctk.CTkButton(
        page, text="+ Add New Customer", width=190, height=36, corner_radius=10,
        fg_color=BUTTON_PRIMARY, hover_color=BUTTON_PRIMARY_HOVER, text_color="white",
        command=open_add_customer_page
    )
    add_customer_btn.place(x=CONTENT_WIDTH - PAGE_MARGIN - 200, y=12)

    # SEARCH BAR
    # "Search by" pill
    search_pill = ctk.CTkFrame(page, fg_color=HEADER_BACKGROUND, corner_radius=8, width=120, height=36)
    search_pill.place(x=PAGE_MARGIN, y=65)
    ctk.CTkLabel(search_pill, text="Search by", font=("Arial", 13, "bold"),
                 text_color=TEXT_PRIMARY).place(relx=0.5, rely=0.5, anchor="center")

    search_field = tk.StringVar(value="First Name")
    search_dropdown = ctk.CTkComboBox(
        page, variable=search_field, values=["First Name", "Last Name", "Email"],
        width=150, height=36, corner_radius=8, fg_color="white",
        border_width=1, border_color=BORDER_COLOR, button_color="white",
        button_hover_color=BUTTON_SECONDARY
    )
    search_dropdown.place(x=PAGE_MARGIN + 130, y=65)

    search_query = tk.StringVar()
    search_entry = ctk.CTkEntry(
        page, textvariable=search_query, placeholder_text="Enter", width=240, height=36,
        corner_radius=8, fg_color="white", border_width=1, border_color=BORDER_COLOR
    )
    search_entry.place(x=PAGE_MARGIN + 300, y=65)

    # Search button (with image)
    icon_search = load_ctk_image(SEARCH_ICON_PATH, (22, 22))
    search_btn = ctk.CTkButton(
        page, image=icon_search, text="", width=40, height=36, corner_radius=8,
        fg_color=BUTTON_SECONDARY, hover_color=BUTTON_PRIMARY_HOVER
    )
    search_btn.place(x=PAGE_MARGIN + 550, y=65)

    show_all_btn = ctk.CTkButton(
        page, text="Show all", width=100, height=36, corner_radius=8,
        fg_color=BUTTON_SECONDARY, hover_color=BUTTON_PRIMARY_HOVER, text_color=TEXT_PRIMARY
    )
    show_all_btn.place(x=PAGE_MARGIN + 600, y=65)

    # TABLE HEADER
    table_width = CONTENT_WIDTH - (PAGE_MARGIN * 2)
    header_frame = ctk.CTkFrame(page, fg_color=HEADER_BACKGROUND, corner_radius=10, width=table_width, height=36)
    header_frame.place(x=PAGE_MARGIN, y=120)

    headers = [
        ("ID", 50),
        ("First Name", 140),
        ("Last Name", 140),
        ("Email", 240),
        ("Phone", 160),
        ("Actions", 80),
    ]
    offset = 10
    for col, w in headers:
        ctk.CTkLabel(header_frame, text=col, font=("Arial", 12, "bold"),
                     text_color=TEXT_PRIMARY).place(x=offset, y=8)
        offset += w



if __name__ == "__main__":
    ctk.set_appearance_mode("light")

    app = ctk.CTk()
    app.title("Customers")
    app.geometry("1000x720")

    host = ctk.CTkFrame(app, fg_color=PAGE_BACKGROUND)
    host.pack(fill="both", expand=True)

    customers_list_page_content(host, page_color=PAGE_BACKGROUND)
    app.mainloop()
