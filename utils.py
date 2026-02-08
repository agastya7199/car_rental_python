from PIL import Image,ImageTk
from config import Config
import mysql.connector
import re
import customtkinter as ctk 

def connect_to_database():
    conn = mysql.connector.connect(
    host = Config.host,
    user = Config.user,
    password = Config.password,
    database = Config.database)
    return conn
    

def resize_image(size,image_url):
    """ Function to resize an image.
    Args:
    size (tuple): size of the image
    image_url (str): url of the image
    Returns:Resized image
    """
    # Load the original image
    original_image = Image.open(f'{image_url}')
    resized_image = original_image.resize((size[0], size[1]))   
    tk_image = ImageTk.PhotoImage(resized_image)
    return tk_image


# Function to verify login credentials
def authenticate_user(username, password):

    conn = connect_to_database()
    cursor = conn.cursor()

    select_query = "SELECT password, role FROM users WHERE username = %s"   # SQL query to fetch password and role of the entered username
    cursor.execute(select_query, (username,))
    user = cursor.fetchone()        # Fetch one matching record
    conn.close()

    if not user:
        return (None, "Invalid Username")   

    saved_password, role = user

    if password == "":
        return (None, "Empty Password")     

    if saved_password != password:
        return (None, "Incorrect Password") 

    return ((username, role), "Logged In")  


# Function to check if username already exists in DB
def username_exists(conn, username):
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM users WHERE username = %s LIMIT 1", (username,))
    exists = cur.fetchone() is not None         # returns True if a record was found
    cur.close()
    return exists

# Function to create a new employee (signup page)
def create_employee(firstname, lastname, email, phone, username, password):
    conn = connect_to_database()
    cursor = conn.cursor()

    # check duplicate username
    if username_exists(conn, username):
        cursor.close()
        conn.close()
        return False, "Username already exists!"

    insert_sql = (
        "INSERT INTO users (username, password, firstname, lastname, email, phone) "
        "VALUES (%s, %s, %s, %s, %s, %s)"
    )

    cursor.execute(insert_sql, (username, password, firstname, lastname, email, phone))

    conn.commit()
    cursor.close()
    conn.close()
    return True, "Employee account created successfully."


def create_customer(firstname, lastname, email, phone, street, city, state, zip_code):

    conn = connect_to_database()
    cursor = conn.cursor()

    insert_sql = """
            INSERT INTO customers
            (firstname, lastname, email, phone, street, city, state, zip_code)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
    cursor.execute(insert_sql, (
            firstname,
            lastname,
            email,
            phone,
            street,
            city,
            state,
            zip_code
        ))
    conn.commit()
    cursor.close()
    conn.close()
    return True, "Customer added successfully."

