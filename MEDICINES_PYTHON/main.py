from services import InventoryManager

db = InventoryManager

# Add medicine
db.add_medicine(1, "Paracetamol 500mg", "Cipla", "Tablet", 5.0, 20)

# Add batches (valid future dates)
db.procure(1, "B101", "2025-01-01", "2027-03-10", 50, 3.0)
db.procure(1, "B102", "2025-02-01", "2027-02-15", 30, 3.2)

# Sell
db.sell(1, 60)
db.sell(1, 20)
db.sell(1, 15)
db.sell(1, 10)
