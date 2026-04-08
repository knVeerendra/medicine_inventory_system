import matplotlib.pyplot as plt

# ------------------ STOCK REPORT ------------------
def stock_report(inventory):
    print("\n📦 Stock Report:")
    for med in inventory.medicines.values():
        total = sum(b.qty for b in med.batches if not b.is_expired())
        print(med.name, "=>", total)


# ------------------ VIEW BATCHES ------------------
def view_batches(db):
    db.cur.execute("SELECT * FROM batches")
    data = db.cur.fetchall()

    if not data:
        print("\nNo batches found")
    else:
        print("\n📦 Procured Medicines (Batches):")
        for row in data:
            print(row)


# ------------------ NEAR EXPIRY ------------------
def near_expiry_report(db):
    db.cur.execute("""
        SELECT med_id, batch_no, exp_date 
        FROM batches
        WHERE exp_date BETWEEN CURDATE() 
        AND DATE_ADD(CURDATE(), INTERVAL 30 DAY)
    """)

    data = db.cur.fetchall()

    if not data:
        print("\nNo near expiry medicines")
    else:
        print("\n⏰ Near Expiry Medicines:")
        for row in data:
            print(row)


# ------------------ GRAPH 1: MONTHLY SALES ------------------
def monthly_sales_graph(db):
    db.cur.execute("""
    SELECT MONTH(date), SUM(total)
    FROM sales
    GROUP BY MONTH(date)
""")
    data = db.cur.fetchall()

    if not data:
        print("No sales data")
        return

    months = [str(d[0]) for d in data]
    totals = [d[1] for d in data]

    plt.figure()
    plt.bar(months, totals)
    plt.title("Monthly Sales Report")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.show()


# ------------------ GRAPH 2: TOP SELLING ------------------
def top_selling_graph(db):
    db.cur.execute("""
        SELECT med_id, SUM(qty)
        FROM sales
        GROUP BY med_id
        ORDER BY SUM(qty) DESC
        LIMIT 5
    """)

    data = db.cur.fetchall()

    if not data:
        print("No sales data")
        return

    meds = [str(d[0]) for d in data]
    qty = [d[1] for d in data]

    import matplotlib.pyplot as plt
    plt.figure()
    plt.bar(meds, qty)
    plt.title("Top Selling Medicines")
    plt.xlabel("Medicine ID")
    plt.ylabel("Quantity Sold")
    plt.show()

# ------------------ GRAPH 3: EXPIRY DISTRIBUTION ------------------
def expiry_graph(db):
    db.cur.execute("""
        SELECT MONTH(exp_date), COUNT(*)
        FROM batches
        GROUP BY MONTH(exp_date)
    """)

    data = db.cur.fetchall()

    if not data:
        print("No batch data")
        return

    months = [str(d[0]) for d in data]
    counts = [d[1] for d in data]

    plt.figure()
    plt.bar(months, counts)
    plt.title("Expiry Distribution")
    plt.xlabel("Month")
    plt.ylabel("Number of Batches")
    plt.show()