import mysql.connector
from datetime import datetime

class DBManager:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="medicine_db"
        )
        self.cur = self.conn.cursor()

    # ------------------ MEDICINE ------------------
    def add_medicine(self, med_id, name, company, category, price, reorder_level):
        self.cur.execute("""
            INSERT IGNORE INTO medicines 
            (med_id, name, company, category, price, reorder_level)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (med_id, name, company, category, price, reorder_level))
        self.conn.commit()

    # ------------------ BATCH / PROCUREMENT ------------------
    def add_batch(self, batch_no, med_id, mfg_date, exp_date, qty, cost):
        
        # Check if batch exists
        self.cur.execute("""
            SELECT qty FROM batches 
            WHERE batch_no=%s AND med_id=%s
        """, (batch_no, med_id))

        result = self.cur.fetchone()

        if result:
            # Update existing batch
            self.cur.execute("""
                UPDATE batches 
                SET qty = qty + %s 
                WHERE batch_no=%s AND med_id=%s
            """, (qty, batch_no, med_id))
        else:
            # Insert new batch
            self.cur.execute("""
                INSERT INTO batches 
                (batch_no, med_id, mfg_date, exp_date, qty, cost)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (batch_no, med_id, mfg_date, exp_date, qty, cost))

        # Save procurement history (IMPORTANT ⭐)
        self.cur.execute("""
            INSERT INTO procurements 
            (med_id, batch_no, date, qty_added, cost)
            VALUES (%s,%s,%s,%s,%s)
        """, (med_id, batch_no, datetime.now().date(), qty, cost))

        self.conn.commit()

    # ------------------ FEFO ------------------
    def get_batches_fefo(self, med_id):
        self.cur.execute("""
            SELECT batch_no, exp_date, qty
            FROM batches
            WHERE med_id = %s AND exp_date >= CURDATE()
            ORDER BY exp_date ASC
        """, (med_id,))
        return self.cur.fetchall()

    # ------------------ UPDATE STOCK ------------------
    def update_batch_qty(self, batch_no, med_id, qty):
        self.cur.execute("""
            UPDATE batches 
            SET qty=%s 
            WHERE batch_no=%s AND med_id=%s
        """, (qty, batch_no, med_id))
        self.conn.commit()

    # ------------------ SALES ------------------
    def add_sale(self, med_id, qty, total):
        self.cur.execute("""
            INSERT INTO sales (med_id, date, qty, total)
            VALUES (%s,%s,%s,%s)
        """, (med_id, datetime.now().date(), qty, total))
        self.conn.commit()

    # ------------------ REPORTS ------------------
    def get_sales(self):
        self.cur.execute("SELECT * FROM sales")
        return self.cur.fetchall()

    def get_low_stock(self):
        self.cur.execute("""
            SELECT m.med_id, m.name, SUM(b.qty) as total
            FROM medicines m
            JOIN batches b ON m.med_id = b.med_id
            GROUP BY m.med_id
            HAVING total <= m.reorder_level
        """)
        return self.cur.fetchall()

    def get_near_expiry(self):
        self.cur.execute("""
            SELECT * FROM batches
            WHERE exp_date BETWEEN CURDATE() 
            AND DATE_ADD(CURDATE(), INTERVAL 30 DAY)
        """)
        return self.cur.fetchall()