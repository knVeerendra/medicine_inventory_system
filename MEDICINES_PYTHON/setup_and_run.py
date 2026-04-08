import mysql.connector
from datetime import datetime

# ------------------ CONNECT ------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)
cur = conn.cursor()

# ------------------ CREATE DB ------------------
cur.execute("CREATE DATABASE IF NOT EXISTS medicine_inventory")
cur.execute("USE medicine_inventory")

# ------------------ CREATE TABLES ------------------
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

cur.execute("""
CREATE TABLE IF NOT EXISTS batches (
    batch_no VARCHAR(20),
    med_id INT,
    mfg_date DATE,
    exp_date DATE,
    qty INT,
    cost FLOAT,
    PRIMARY KEY (batch_no, med_id)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    med_id INT,
    date DATE,
    qty INT,
    total FLOAT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS procurements (
    proc_id INT AUTO_INCREMENT PRIMARY KEY,
    med_id INT,
    batch_no VARCHAR(20),
    date DATE,
    qty_added INT,
    cost FLOAT
)
""")

# ------------------ CLEAR OLD DATA ------------------

cur.execute("SET SQL_SAFE_UPDATES = 0")

cur.execute("DELETE FROM sales")
cur.execute("DELETE FROM procurements")
cur.execute("DELETE FROM batches")
cur.execute("DELETE FROM medicines")

conn.commit()

# ------------------ INSERT DATA ------------------
cur.execute("""
INSERT INTO medicines VALUES
(1, 'Paracetamol 500mg', 'Cipla', 'Tablet', 5.0, 20)
""")

cur.execute("""
INSERT INTO batches VALUES
('B101', 1, '2025-01-01', '2027-03-10', 50, 3.0),
('B102', 1, '2025-02-01', '2027-02-15', 30, 3.2)
""")

conn.commit()

# ------------------ FEFO SELL ------------------
cur.execute("""
SELECT batch_no, qty FROM batches
WHERE med_id = 1 AND exp_date >= CURDATE()
ORDER BY exp_date
""")

batches = cur.fetchall()
qty_to_sell = 60
total_price = 0
price = 5.0

print("\n🧾 Selling using FEFO:")

for batch_no, qty in batches:
    if qty_to_sell == 0:
        break

    if qty <= qty_to_sell:
        cur.execute("UPDATE batches SET qty=0 WHERE batch_no=%s", (batch_no,))
        print(f" Sold {qty} from batch {batch_no}")
        total_price += qty * price
        qty_to_sell -= qty
    else:
        cur.execute("UPDATE batches SET qty=%s WHERE batch_no=%s",
                    (qty - qty_to_sell, batch_no))
        print(f" Sold {qty_to_sell} from batch {batch_no}")
        total_price += qty_to_sell * price
        qty_to_sell = 0

# Save sale
cur.execute("""
INSERT INTO sales (med_id, date, qty, total)
VALUES (%s,%s,%s,%s)
""", (1, datetime.now().date(), 60, total_price))

conn.commit()

print(f"✅ Sale successful | Total = {total_price}")

# ------------------ SHOW SALES ------------------
print("\n📊 Sales Data:")
cur.execute("SELECT * FROM sales")
for row in cur.fetchall():
    print(row)

conn.close()