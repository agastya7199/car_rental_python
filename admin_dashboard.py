import customtkinter as ctk
import tkinter as tk
from utils import resize_image, connect_to_database,authenticate_user
import mysql.connector
import subprocess
import sys

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# MAIN WINDOW
admin_dashboard_window = ctk.CTk()
admin_dashboard_window.title("Admin_Dashboard")
admin_dashboard_window.geometry("1100x700")
admin_dashboard_window.resizable(False, False)
admin_dashboard_window.configure(fg_color="white")


menu_bar_color = "#D7ECFF"          
indicator_height = 30
indicator_width = 6
indicator_bar_color = "#1E0962"
dashboard_menu_label_color = "#334155"
page_background_color = "white"
menu_item_font = ("Arial", 14)
active_font = ("Arial", 14, "bold")


# Content frame
page_frame = ctk.CTkFrame(admin_dashboard_window, width=850, height=700)
page_frame.pack_propagate(False)
page_frame.place(x=250, y=0)


title_label = ctk.CTkLabel(
    admin_dashboard_window,
    text="Admin Dashboard",
    font=( "Arial", 30,"bold"),
    text_color="#1a1a1a"
)
title_label.place(relx=0.5, y=20, anchor="n")

admin_dashboard_window.mainloop()
