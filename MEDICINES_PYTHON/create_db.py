import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="student"
)

cur = conn.cursor()

# Create DB
cur.execute("CREATE DATABASE IF NOT EXISTS medicine_inventory")
cur.execute("USE medicine_inventory")

# ------------------ MEDICINES ------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    med_id INT PRIMARY KEY,
    name VARCHAR(100),
    company VARCHAR(100),
    category VARCHAR(50),
    price FLOAT,
    reorder_level INT
)
""")

# ------------------ BATCHES ------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS batches (
    batch_no VARCHAR(20),
    med_id INT,
    mfg_date DATE,
    exp_date DATE,
    qty INT,
    cost FLOAT,
    PRIMARY KEY (batch_no, med_id),
    FOREIGN KEY (med_id) REFERENCES medicines(med_id)
)
""")

# ------------------ PROCUREMENT ------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS procurements (
    proc_id INT AUTO_INCREMENT PRIMARY KEY,
    med_id INT,
    batch_no VARCHAR(20),
    date DATE,
    qty_added INT,
    cost FLOAT,
    FOREIGN KEY (med_id) REFERENCES medicines(med_id)
)
""")

# ------------------ SALES ------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    med_id INT,
    date DATE,
    qty INT,
    total FLOAT,
    FOREIGN KEY (med_id) REFERENCES medicines(med_id)
)
""")

conn.commit()
conn.close()

print("✅ Database fully ready ")