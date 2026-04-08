from reports import sales_graph
from services import InventoryManager

db = InventoryManager()

sales_graph(db)