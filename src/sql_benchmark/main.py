import sqlite3

from sql_benchmark.database.schema import create_table
from sql_benchmark.database.data_generator import generate_data

connection = sqlite3.connect("shop.db")

connection.execute("PRAGMA foreign_keys = ON;")

create_table(connection)

customers, products, orders, order_items = generate_data(
    num_customers=100,
    num_products=50,
    num_orders=500,
    seed=42
)