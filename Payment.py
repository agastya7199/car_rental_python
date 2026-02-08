# speedy_rentals_merged.py
import os
import tkinter as tk
import customtkinter as ctk
from PIL import Image
from datetime import date
import calendar

# =========================
# THEME / COLORS
# =========================
RAIL_BG   = "#D6EBFF"   # sidebar
PAGE_BG   = "white"
TEXT_DARK = "#0F172A"
ACTIVE_BG = "#BEDCF9"
HOVER_BG  = "#E7F2FD"
DIVIDER   = "#CBD5E1"
BORDER    = "#9EC1E8"
PRIMARY   = "#3B82F6"
PRIMARY_H = "#2563EB"

# =========================
# LAYOUT CONSTANTS
# =========================
RAIL_WIDTH = 300
ICON_SIZE  = (26, 26)
LOGO_SIZE  = (28, 28)

# Page grid for Return & Pay
X_LEFT   = 50
X_RIGHT  = 560
TITLE_Y  = 54
TOPBAR_Y = 18

# =========================
# ICON PATHS (put PNGs in images/)
# =========================
ICON_PATHS = {
    "logo"        : "images/Dashboard/Logo.png",
    "dashboard"   : "images/Dashboard/Home_Dashboard.png" ,
    "customers"   : "images/Dashboard/People_Customer.png",
    "vehicles"    : "images/Dashboard/Vehicles.png",
    "reservations": "images/Dashboard/Reservation.png",
    "payments"    : "images/Dashboard/Payment.png",
    "reports"     : "images/Dashboard/Reports.png",
}

# =========================
# UTIL HELPERS
# =========================
def load_ctk_image(path, size):
    """Load CTkImage, fall back to transparent if file missing."""
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        img = Image.open(path).convert("RGBA")
        img = img.resize(size, Image.LANCZOS)
        return ctk.CTkImage(light_image=img, dark_image=img, size=size)
    except Exception:
        from PIL import Image as _Image
        blank = _Image.new("RGBA", size, (0, 0, 0, 0))
        return ctk.CTkImage(light_image=blank, dark_image=blank, size=size)

def _quarter_hours():
    """['01:00 AM', '01:15 AM', ..., '12:45 PM']"""
    out = []
    for h in range(0, 24):
        for m in (0, 15, 30, 45):
            ampm = "AM" if h < 12 else "PM"
            hour12 = h % 12 or 12
            out.append(f"{hour12:02d}:{m:02d} {ampm}")
    return out

def _open_calendar_picker(parent, target_var: tk.StringVar):
    """Simple calendar popup; writes MM/DD/YYYY to target_var."""
    today = date.today()
    state = {"year": today.year, "month": today.month}

    top = ctk.CTkToplevel(parent)
    top.title("Select Date")
    top.resizable(False, False)
    top.geometry("+{}+{}".format(parent.winfo_rootx()+420, parent.winfo_rooty()+120))

    header = ctk.CTkFrame(top, fg_color="white")
    header.pack(fill="x", padx=12, pady=(12, 6))

    body = ctk.CTkFrame(top, fg_color="white")
    body.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    title_lbl = ctk.CTkLabel(header, text="", font=("Arial", 16, "bold"), text_color=TEXT_DARK)
    title_lbl.pack(side="left", padx=(6, 12))

    def render():
        for w in body.winfo_children():
            w.destroy()
        title_lbl.configure(text=f"{calendar.month_name[state['month']]} {state['year']}")

        row0 = ctk.CTkFrame(body, fg_color="white")
        row0.pack(fill="x")
        for wd in ["Su","Mo","Tu","We","Th","Fr","Sa"]:
            ctk.CTkLabel(row0, text=wd, width=40, text_color=TEXT_DARK).pack(side="left", padx=2, pady=2)

        cal = calendar.monthcalendar(state["year"], state["month"])
        for week in cal:
            row = ctk.CTkFrame(body, fg_color="white")
            row.pack(fill="x")
            for d in week:
                if d == 0:
                    ctk.CTkLabel(row, text=" ", width=40).pack(side="left", padx=2, pady=2)
                else:
                    def mkcmd(day=d):
                        def _select():
                            target_var.set(f"{state['month']:02d}/{day:02d}/{state['year']}")
                            top.destroy()
                        return _select
                    ctk.CTkButton(row, text=str(d), width=40, height=32,
                                  fg_color="#E7F0FB", hover_color="#DFE7F2",
                                  text_color=TEXT_DARK, corner_radius=6,
                                  command=mkcmd()).pack(side="left", padx=2, pady=2)

    def prev_month():
        if state["month"] == 1:
            state["month"] = 12
            state["year"] -= 1
        else:
            state["month"] -= 1
        render()

    def next_month():
        if state["month"] == 12:
            state["month"] = 1
            state["year"] += 1
        else:
            state["month"] += 1
        render()

    ctk.CTkButton(header, text="◀", width=34, height=28,
                  fg_color="#E3E8EE", hover_color="#DFE7F2",
                  text_color=TEXT_DARK, command=prev_month).pack(side="right", padx=(6, 2))
    ctk.CTkButton(header, text="▶", width=34, height=28,
                  fg_color="#E3E8EE", hover_color="#DFE7F2",
                  text_color=TEXT_DARK, command=next_month).pack(side="right", padx=(2, 6))

    render()

def _show_receipt_popup(root, rid, base_due, dmg, late, rdate, rtime, status):
    def money(s):
        try: return float(str(s).replace("$", "").replace(",", "").strip() or 0)
        except: return 0.0
    total = money(base_due) + money(dmg) + money(late)
    text = f"""=== Speedy Rentals - Receipt ===
Reservation ID : {rid}
Return Date    : {rdate}  {rtime}

Base Due       : {base_due}
Damage Fee     : {dmg}
Late Fee       : {late}
-------------------------------
Total Charges  : $ {total:,.2f}
Payment Status : {status}

Thank you for renting with Speedy Rentals!"""
    win = ctk.CTkToplevel(root)
    win.title("Receipt")
    win.geometry("520x520")
    tb = ctk.CTkTextbox(win, width=480, height=440)
    tb.pack(padx=16, pady=16)
    tb.insert("1.0", text)
    tb.configure(state="disabled")
    ctk.CTkButton(win, text="Close", width=120, command=win.destroy).pack(pady=(0, 16))

# =========================
# SIDEBAR (LEFT RAIL)
# =========================
class NavButton(ctk.CTkFrame):
    def __init__(self, master, text, image, command=None, active=False):
        super().__init__(master, fg_color="transparent")
        self.command = command
        self.active = active

        self.pill = ctk.CTkFrame(self, fg_color=ACTIVE_BG if active else "transparent",
                                 corner_radius=10)
        self.pill.pack(fill="x", padx=10, pady=6)

        inner = ctk.CTkFrame(self.pill, fg_color="transparent")
        inner.pack(fill="x", padx=12, pady=8)

        self.icon_label = ctk.CTkLabel(inner, image=image, text="", width=28)
        self.icon_label.pack(side="left")

        self.text_label = ctk.CTkLabel(inner, text=text, font=("Arial", 16, "bold"),
                                       text_color=TEXT_DARK)
        self.text_label.pack(side="left", padx=12)

        for w in (self.pill, inner, self.icon_label, self.text_label):
            w.bind("<Enter>", lambda e: self._hover(True))
            w.bind("<Leave>", lambda e: self._hover(False))
            w.bind("<Button-1>", self._click)

    def set_active(self, is_active: bool):
        self.active = is_active
        self.pill.configure(fg_color=ACTIVE_BG if is_active else "transparent")

    def _hover(self, on: bool):
        if not self.active:
            self.pill.configure(fg_color=HOVER_BG if on else "transparent")

    def _click(self, *_):
        if self.command:
            self.command()

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, on_nav_change, default_active="payments"):
        super().__init__(master, fg_color=RAIL_BG, width=RAIL_WIDTH)
        self.on_nav_change = on_nav_change
        self.buttons = {}

        # Brand
        brand = ctk.CTkFrame(self, fg_color=RAIL_BG)
        brand.pack(fill="x", padx=14, pady=(18, 10))
        logo_img = load_ctk_image(ICON_PATHS["logo"], LOGO_SIZE)
        ctk.CTkLabel(brand, image=logo_img, text="").pack(side="left", padx=(2, 8))
        brand.logo_ref = logo_img
        ctk.CTkLabel(brand, text="Speedy Rentals", font=("Arial", 22, "bold"),
                     text_color=TEXT_DARK).pack(side="left")

        # Divider
        tk.Frame(self, bg=DIVIDER, height=1).pack(fill="x", padx=8, pady=(8, 6))

        # Nav list
        self._add_nav("dashboard",   "Dashboard",    ICON_PATHS["dashboard"],   active=(default_active=="dashboard"))
        self._add_nav("customers",   "Customers",    ICON_PATHS["customers"],   active=(default_active=="customers"))
        self._add_nav("vehicles",    "Vehicles",     ICON_PATHS["vehicles"],    active=(default_active=="vehicles"))
        self._add_nav("reservations","Reservations", ICON_PATHS["reservations"],active=(default_active=="reservations"))
        self._add_nav("payments",    "Payments",     ICON_PATHS["payments"],    active=(default_active=="payments"))
        self._add_nav("reports",     "Reports",      ICON_PATHS["reports"],     active=(default_active=="reports"))

        ctk.CTkFrame(self, fg_color=RAIL_BG).pack(expand=True, fill="both")  # spacer

    def _add_nav(self, key, label, icon_path, active=False):
        img = load_ctk_image(icon_path, ICON_SIZE)
        btn = NavButton(self, label, img, command=lambda k=key: self._select(k), active=active)
        btn.pack(fill="x")
        btn.icon_ref = img
        self.buttons[key] = btn

    def _select(self, key):
        for k, b in self.buttons.items():
            b.set_active(k == key)
        if self.on_nav_change:
            self.on_nav_change(key)

# =========================
# RETURN & PAY PAGE (CONTENT)
# =========================
def return_pay_page_content(parent_frame, page_color=PAGE_BG):
    # clear content frame
    for w in parent_frame.winfo_children():
        w.destroy()

    root = ctk.CTkFrame(parent_frame, fg_color=page_color, width=980, height=700)
    root.pack(fill="both", expand=True)

    # Top Bar (right)
    RIGHT_EDGE_RELX = 0.975
    ctk.CTkButton(root, text="↩", width=40, height=32, fg_color=PAGE_BG,
                  hover_color="#F1F5F9", text_color=TEXT_DARK, corner_radius=6,
                  border_width=0, command=lambda: print("Back clicked")
                  ).place(relx=RIGHT_EDGE_RELX, y=TOPBAR_Y, anchor="ne")

    top_actions = ctk.CTkFrame(root, fg_color=PAGE_BG)
    top_actions.place(relx=RIGHT_EDGE_RELX, y=TOPBAR_Y, anchor="ne")
    acct_btn = ctk.CTkButton(top_actions, text="My Account", width=110, height=28,
                             fg_color=PAGE_BG, hover_color="#F1F5F9",
                             text_color=TEXT_DARK, corner_radius=6, border_width=0)
    logout_btn = ctk.CTkButton(top_actions, text="Logout", width=90, height=28,
                               fg_color=PAGE_BG, hover_color="#F1F5F9",
                               text_color=TEXT_DARK, corner_radius=6, border_width=0)
    logout_btn.pack(side="right")
    acct_btn.pack(side="right", padx=(0, 14))

    # Title (left)
    ctk.CTkLabel(root, text="💲", font=("Arial", 26), text_color=TEXT_DARK).place(x=X_LEFT-32, y=TITLE_Y)
    ctk.CTkLabel(root, text="Return & Pay", font=("Arial", 24, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=TITLE_Y)

    # Primary action under top-right row
    add_payment_btn = ctk.CTkButton(root, text="Add New Payment", width=240, height=46,
                                    fg_color=PRIMARY, hover_color=PRIMARY_H, text_color="white",
                                    corner_radius=10, command=lambda: print("Add Payment"))
    add_payment_btn.place(relx=RIGHT_EDGE_RELX, y=TITLE_Y, anchor="ne")

    # Reservation search
    ctk.CTkLabel(root, text="Enter Reservation ID", font=("Arial", 20, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=120)
    res_id_var = tk.StringVar()
    ctk.CTkEntry(root, width=300, height=36, textvariable=res_id_var,
                 fg_color="#E7F0FB", border_color=BORDER, text_color=TEXT_DARK).place(x=X_RIGHT, y=118)
    ctk.CTkButton(root, text="Search", width=88, height=36,
                  fg_color="#E3E8EE", hover_color="#DFE7F2",
                  text_color=TEXT_DARK, command=lambda: print("Search clicked")
                  ).place(x=X_RIGHT+310, y=118)

    # Left column: Vehicle Inspection
    y0 = 180
    ctk.CTkLabel(root, text="Vehicle Inspection", font=("Arial", 18, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=y0)

    ctk.CTkLabel(root, text="Damage Notes", font=("Arial", 14, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=y0+40)
    damage_var = tk.StringVar(value="$ 100")
    ctk.CTkEntry(root, width=180, height=34, textvariable=damage_var,
                 fg_color="#F4F6F8", border_color=BORDER,
                 text_color=TEXT_DARK, state="disabled").place(x=X_LEFT, y=y0+70)

    ctk.CTkLabel(root, text="Late Fee", font=("Arial", 14, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=y0+120)
    late_var = tk.StringVar(value="$ 0")
    ctk.CTkEntry(root, width=180, height=34, textvariable=late_var,
                 fg_color="#F4F6F8", border_color=BORDER,
                 text_color=TEXT_DARK, state="disabled").place(x=X_LEFT, y=y0+150)

    ctk.CTkLabel(root, text="Base Due", font=("Arial", 14),
                 text_color=TEXT_DARK).place(x=X_LEFT+200, y=y0+40)
    base_due_var = tk.StringVar(value="0.00")
    ctk.CTkEntry(root, width=160, height=34, textvariable=base_due_var, state="disabled").place(x=X_LEFT+200, y=y0+70)

    # Right column: Return Date & Time
    ctk.CTkLabel(root, text="Return Date/time", font=("Arial", 14, "bold"),
                 text_color=TEXT_DARK).place(x=X_RIGHT, y=y0)

    return_date_var = tk.StringVar(value="10/28/2025")
    ctk.CTkEntry(root, width=160, height=34, textvariable=return_date_var,
                 fg_color="#F4F6F8", border_color=BORDER, state="disabled").place(x=X_RIGHT, y=y0+26)

    ctk.CTkButton(root, text="📅", width=42, height=34, corner_radius=6,
                  fg_color="#E3E8EE", hover_color="#DFE7F2", text_color=TEXT_DARK,
                  command=lambda: _open_calendar_picker(root, return_date_var)
                  ).place(x=X_RIGHT+165, y=y0+26)

    time_values = _quarter_hours()
    time_var = tk.StringVar(value="10:00 AM")
    ctk.CTkOptionMenu(root, values=time_values, variable=time_var, width=150).place(x=X_RIGHT+220, y=y0+26)

    # Totals & Payment Status (left)
    ctk.CTkLabel(root, text="Final Charges and Payment", font=("Arial", 18, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=y0+230)
    total_lbl = ctk.CTkLabel(root, text="$ 650.0", font=("Arial", 32, "bold"), text_color=TEXT_DARK)
    total_lbl.place(x=X_LEFT, y=y0+270)

    ctk.CTkLabel(root, text="Payment status", font=("Arial", 14, "bold"),
                 text_color=TEXT_DARK).place(x=X_LEFT, y=y0+335)
    pay_status = tk.StringVar(value="Pending")
    ctk.CTkRadioButton(root, text="Pending", variable=pay_status, value="Pending",
                       text_color=TEXT_DARK).place(x=X_LEFT, y=y0+365)
    ctk.CTkRadioButton(root, text="Partial Payment", variable=pay_status, value="Partial",
                       text_color=TEXT_DARK).place(x=X_LEFT+130, y=y0+365)

    # Generate Receipt (under radios)
    ctk.CTkButton(
        root, text="Generate Receipt", width=240, height=50,
        fg_color=PRIMARY, hover_color=PRIMARY_H,
        text_color="white", corner_radius=10,
        command=lambda: _show_receipt_popup(
            root, (res_id_var.get().strip() or "N/A"),
            base_due_var.get(), damage_var.get(),
            late_var.get(), return_date_var.get(),
            time_var.get(), pay_status.get()
        )
    ).place(x=X_LEFT, y=y0+420)

# =========================
# MAIN APP (SIDEBAR + CONTENT)
# =========================
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Speedy Rentals")
        self.geometry("1200x760")
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        # Sidebar
        self.sidebar = Sidebar(self, self.on_nav_change, default_active="payments")
        self.sidebar.pack(side="left", fill="y")

        # Content area (pages render here)
        self.content = ctk.CTkFrame(self, fg_color=PAGE_BG)
        self.content.pack(side="right", fill="both", expand=True)

        # Start on Payments page
        return_pay_page_content(self.content)

    def on_nav_change(self, key: str):
        # Wire additional pages here as you build them.
        for w in self.content.winfo_children():
            w.destroy()

        if key == "payments":
            return_pay_page_content(self.content)
        else:
            # simple placeholders for other items
            holder = ctk.CTkFrame(self.content, fg_color=PAGE_BG)
            holder.pack(fill="both", expand=True)
            ctk.CTkLabel(holder, text=f"{key.capitalize()} page",
                         font=("Arial", 26, "bold"), text_color=TEXT_DARK).place(x=40, y=30)
            ctk.CTkLabel(holder, text="(Pages to be added.)",
                         font=("Arial", 16), text_color="#475569").place(x=42, y=70)

# =========================
# RUN
# =========================
if __name__ == "__main__":
    app = App()
    app.mainloop()
