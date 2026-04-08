import tkinter as tk
from PIL import Image, ImageTk
from tkinter import messagebox
from services import InventoryManager
from reports import view_batches, near_expiry_report
from reports import view_batches, near_expiry_report, monthly_sales_graph, top_selling_graph, expiry_graph
db = InventoryManager()

# ------------------ FUNCTIONS ------------------

def add_medicine():
    try:
        db.add_medicine(
            int(entry_id.get()),
            entry_name.get(),
            entry_company.get(),
            entry_category.get(),
            float(entry_price.get()),
            int(entry_reorder.get())
        )
        messagebox.showinfo("Success", "Medicine Added")
    except:
        messagebox.showerror("Error", "Invalid Input")

def add_batch():
    try:
        db.procure(
            int(entry_medid.get()),
            entry_batch.get(),
            entry_mfg.get(),
            entry_exp.get(),
            int(entry_qty.get()),
            float(entry_cost.get())
        )
        messagebox.showinfo("Success", "Batch Added")
    except:
        messagebox.showerror("Error", "Invalid Input")

def sell_medicine():
    try:
        db.sell(
            int(entry_sell_medid.get()),
            int(entry_sell_qty.get())
        )
        messagebox.showinfo("Done", "Sale Completed")
    except:
        messagebox.showerror("Error", "Check Input")

def show_batches():
    view_batches(db)

def show_near_expiry():
    near_expiry_report(db)

# ------------------ UI ------------------

root = tk.Tk()
root.title("Medicine Inventory System")

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f"{screen_width}x{screen_height}")

# ------------------ BACKGROUND ------------------

bg_img = Image.open("medicines.png")
bg_img = bg_img.resize((screen_width, screen_height), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ------------------ CENTER FRAME ------------------

center_frame = tk.Frame(root)
center_frame.place(relx=0.5, rely=0.5, anchor="center", width=750, height=600)

# ------------------ PANEL IMAGE ------------------

panel_img = Image.open("medicines.png")
panel_img = panel_img.resize((750, 600), Image.LANCZOS)
panel_photo = ImageTk.PhotoImage(panel_img)

panel_label = tk.Label(center_frame, image=panel_photo)
panel_label.place(x=0, y=0, relwidth=1, relheight=1)

# ------------------ SCROLL ------------------

canvas = tk.Canvas(center_frame, highlightthickness=0)
canvas.place(x=0, y=0, relwidth=1, relheight=1)

scrollbar = tk.Scrollbar(center_frame, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

scrollable_frame = tk.Frame(canvas)

canvas.create_window((375, 0), window=scrollable_frame, anchor="n")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

def _on_mouse_wheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", _on_mouse_wheel)

# ------------------ HEADER ------------------

tk.Label(scrollable_frame,
         text=" Medicine Inventory System",
         font=("Arial", 24, "bold"),
         fg="#003366").pack(pady=20)

# ------------------ BUTTONS ------------------

def styled_button(parent, text, color, command):
    return tk.Button(parent,
                     text=text,
                     bg=color,
                     fg="white",
                     font=("Arial", 12, "bold"),
                     width=25,
                     height=2,
                     bd=0,
                     command=command)

styled_button(scrollable_frame, "📦 View Stock", "#009688", show_batches).pack(pady=10)
styled_button(scrollable_frame, "⏰ Near Expiry Report", "#FF9800", show_near_expiry).pack(pady=10)
styled_button(scrollable_frame, "📊 Monthly Sales", "#3F51B5", lambda: monthly_sales_graph(db)).pack(pady=10)
styled_button(scrollable_frame, "🏆 Top Selling", "#673AB7", lambda: top_selling_graph(db)).pack(pady=10)
styled_button(scrollable_frame, "⏳ Expiry Graph", "#E91E63", lambda: expiry_graph(db)).pack(pady=10)
# ------------------ ADD MEDICINE ------------------

frame1 = tk.Frame(scrollable_frame)
frame1.pack(pady=20)

tk.Label(frame1, text="Add Medicine", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

labels1 = ["ID", "Name", "Company", "Category", "Price", "Reorder"]
entries1 = []

for i, text in enumerate(labels1):
    tk.Label(frame1, text=text).grid(row=i+1, column=0, padx=10, pady=6, sticky="e")
    e = tk.Entry(frame1, width=25)
    e.grid(row=i+1, column=1, padx=10, pady=6)
    entries1.append(e)

entry_id, entry_name, entry_company, entry_category, entry_price, entry_reorder = entries1

styled_button(frame1, "Add Medicine", "#4CAF50", add_medicine).grid(row=7, column=0, columnspan=2, pady=15)

# ------------------ ADD BATCH ------------------

frame2 = tk.Frame(scrollable_frame)
frame2.pack(pady=20)

tk.Label(frame2, text="Add Batch", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

labels2 = ["Med ID", "Batch No", "MFG Date", "EXP Date", "Qty", "Cost"]
entries2 = []

for i, text in enumerate(labels2):
    tk.Label(frame2, text=text).grid(row=i+1, column=0, padx=10, pady=6, sticky="e")
    e = tk.Entry(frame2, width=25)
    e.grid(row=i+1, column=1, padx=10, pady=6)
    entries2.append(e)

entry_medid, entry_batch, entry_mfg, entry_exp, entry_qty, entry_cost = entries2

styled_button(frame2, "Add Batch", "#2196F3", add_batch).grid(row=7, column=0, columnspan=2, pady=15)

# ------------------ SELL MEDICINE ------------------

frame3 = tk.Frame(scrollable_frame)
frame3.pack(pady=20)

tk.Label(frame3, text="Sell Medicine", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame3, text="Med ID").grid(row=1, column=0, padx=10, pady=6)
tk.Label(frame3, text="Quantity").grid(row=2, column=0, padx=10, pady=6)

entry_sell_medid = tk.Entry(frame3, width=25)
entry_sell_qty = tk.Entry(frame3, width=25)

entry_sell_medid.grid(row=1, column=1, padx=10, pady=6)
entry_sell_qty.grid(row=2, column=1, padx=10, pady=6)

styled_button(frame3, "Sell", "#f44336", sell_medicine).grid(row=3, column=0, columnspan=2, pady=15)

# ------------------

root.mainloop()