from datetime import datetime

# ------------------ MEDICINE CLASS ------------------
class Medicine:
    def __init__(self, med_id, name, company, category, price, reorder):
        self.med_id = med_id
        self.name = name
        self.company = company
        self.category = category
        self.price = price
        self.reorder = reorder

        self.batches = []        # list → required concept
        self.batch_set = set()   # set → avoid duplicate batches

    def add_batch(self, batch):
        if batch.batch_no not in self.batch_set:
            self.batches.append(batch)
            self.batch_set.add(batch.batch_no)
        else:
            print("⚠ Batch already exists")

    def total_stock(self):
        return sum(batch.qty for batch in self.batches)


# ------------------ BATCH CLASS ------------------
class Batch:
    def __init__(self, batch_no, med_id, mfg_date, exp_date, qty, cost=0):
        self.batch_no = batch_no
        self.med_id = med_id
        self.mfg_date = datetime.strptime(mfg_date, "%Y-%m-%d")
        self.exp_date = datetime.strptime(exp_date, "%Y-%m-%d")
        self.qty = qty
        self.cost = cost

    # Check expired
    def is_expired(self):
        return self.exp_date < datetime.now()

    # Days remaining
    def days_to_expiry(self):
        return (self.exp_date - datetime.now()).days