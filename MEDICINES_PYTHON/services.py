import mysql.connector
from datetime import datetime

class InventoryManager:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="medicine_inventory"
        )
        self.cur = self.conn.cursor()

    # ----------------- ADD MEDICINE -----------------
    def add_medicine(self, med_id, name, company, category, price, reorder_level):
        self.cur.execute("""
            INSERT IGNORE INTO medicines 
            (med_id, name, company, category, price, reorder_level)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (med_id, name, company, category, price, reorder_level))
        self.conn.commit()

    # ----------------- PROCUREMENT -----------------
    def procure(self, med_id, batch_no, mfg_date, exp_date, qty, cost):

        # check if batch exists
        self.cur.execute("""
            SELECT qty FROM batches 
            WHERE batch_no=%s AND med_id=%s
        """, (batch_no, med_id))

        result = self.cur.fetchone()

        if result:
            self.cur.execute("""
                UPDATE batches 
                SET qty = qty + %s
                WHERE batch_no=%s AND med_id=%s
            """, (qty, batch_no, med_id))
        else:
            self.cur.execute("""
                INSERT INTO batches 
                (batch_no, med_id, mfg_date, exp_date, qty, cost)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (batch_no, med_id, mfg_date, exp_date, qty, cost))

        # procurement history (IMPORTANT ⭐)
        self.cur.execute("""
            INSERT INTO procurements 
            (med_id, batch_no, date, qty_added, cost)
            VALUES (%s,%s,%s,%s,%s)
        """, (med_id, batch_no, datetime.now().date(), qty, cost))

        self.conn.commit()

    # ----------------- SELL (FEFO) -----------------
    def sell(self, med_id, qty_to_sell):

        # get price
        self.cur.execute("SELECT price FROM medicines WHERE med_id=%s", (med_id,))
        result = self.cur.fetchone()

        if not result:
            print("❌ Medicine not found")
            return

        price = result[0]

        # FEFO batches
        self.cur.execute("""
            SELECT batch_no, qty, exp_date
            FROM batches
            WHERE med_id = %s
              AND exp_date >= CURDATE()
              AND qty > 0
            ORDER BY exp_date ASC
        """, (med_id,))

        batches = self.cur.fetchall()
        remaining = qty_to_sell
        total_price = 0

        print("\n🧾 Selling using FEFO:")

        for batch_no, qty, exp in batches:
            if remaining == 0:
                break

            if qty <= remaining:
                self.cur.execute("""
                    UPDATE batches SET qty=0 
                    WHERE batch_no=%s AND med_id=%s
                """, (batch_no, med_id))

                total_price += qty * price
                print(f" Sold {qty} from batch {batch_no}")
                remaining -= qty

            else:
                self.cur.execute("""
                    UPDATE batches 
                    SET qty = qty - %s 
                    WHERE batch_no=%s AND med_id=%s
                """, (remaining, batch_no, med_id))

                total_price += remaining * price
                print(f" Sold {remaining} from batch {batch_no}")
                remaining = 0

        if remaining > 0:
            print("❌ Not enough non-expired stock")
            return

        # save sale
        self.cur.execute("""
            INSERT INTO sales (med_id, date, qty, total)
            VALUES (%s,%s,%s,%s)
        """, (med_id, datetime.now().date(), qty_to_sell, total_price))

        self.conn.commit()

        print(f"✅ Sale successful | Total = {total_price}")