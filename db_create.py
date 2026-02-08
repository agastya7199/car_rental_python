from utils import connect_to_database

def create_tables():
    create_users_table_query = """
    CREATE TABLE IF NOT EXISTS users (
        user_id INT NOT NULL AUTO_INCREMENT,
        username VARCHAR(100) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        firstname VARCHAR(100) NOT NULL,
        lastname VARCHAR(100) NOT NULL,
        email VARCHAR(255) NOT NULL UNIQUE,
        phone VARCHAR(50),
        role VARCHAR(50) NOT NULL DEFAULT 'Employee',
        status VARCHAR(50) NOT NULL DEFAULT 'Active',
        created_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY (user_id));"""
    

    create_customers_table_query = """
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INT NOT NULL AUTO_INCREMENT,
        firstname VARCHAR(100) NOT NULL,
        lastname VARCHAR(100) NOT NULL,
        email VARCHAR(255) NOT NULL,
        phone VARCHAR(50),
        street VARCHAR(255),
        city VARCHAR(100),
        state VARCHAR(50),
        zip_code VARCHAR(20),
        created_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY (customer_id));""" 

    conn = connect_to_database()
    cursor = conn.cursor()
    
    admin_insert_query = """INSERT INTO users (username,password,firstname,lastname,email,phone,role,status) values ('admin','admin123','admin','None','admin@gmail.com','9898989899','admin','Active')"""
    
    try: 
        # cursor.execute('DROP TABLE IF EXISTS users;')
        # cursor.execute(create_users_table_query)
        cursor.execute(create_customers_table_query)
        # cursor.execute(admin_insert_query)

    except Exception as e:
        print(e)
    else:
        conn.commit()
        print("Done!")
    finally:
        conn.close()

create_tables()


