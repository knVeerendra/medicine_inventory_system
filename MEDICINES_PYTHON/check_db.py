import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",   # change if needed
        database="medicine_inventory"
    )

    cur = conn.cursor()

    print("\n✅ Connected to Database Successfully")

    # ------------------ SHOW TABLES ------------------
    print("\n📂 Tables in Database:")
    cur.execute("SHOW TABLES")
    for table in cur.fetchall():
        print(" -", table[0])

    # ------------------ MEDICINES ------------------
    print("\n💊 Medicines Table:")
    cur.execute("SELECT * FROM medicines")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No data found")

    # ------------------ BATCHES ------------------
    print("\n📦 Batches Table:")
    cur.execute("SELECT * FROM batches")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No data found")

    # ------------------ PROCUREMENT ------------------
    print("\n📥 Procurement Table:")
    cur.execute("SELECT * FROM procurements")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No data found")

    # ------------------ SALES ------------------
    print("\n💰 Sales Table:")
    cur.execute("SELECT * FROM sales")
    rows = cur.fetchall()
    if rows:
        for r in rows:
            print(r)
    else:
        print("No data found")

    cur.close()
    conn.close()

except mysql.connector.Error as err:
    print("❌ Error:", err)