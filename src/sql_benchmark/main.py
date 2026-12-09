import sqlite3

from sql_benchmark.database.schema import create_table
from sql_benchmark.database.data_generator import generate_data

connection = sqlite3.connect("shop.db")

# Foreign key support
connection.execute("PRAGMA foreign_keys = ON;")

create_table(connection)

# Generate data using fixed seed for reproducibility
customer_data, product_data, order_data, order_item_data = generate_data(
    num_customers=100,
    num_products=50,
    num_orders=500,
    seed=42
)

cursor = connection.cursor()

# Insert data into the database
cursor.executemany(
    "INSERT INTO customers (first_name, last_name, city) VALUES (?, ?, ?)", customer_data
)

cursor.executemany(
    "INSERT INTO products (name, price) VALUES (?, ?)", product_data
)

cursor.executemany(
    "INSERT INTO orders (customer_id, total) VALUES (?, ?)", order_data
)

cursor.executemany(
    "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)", order_item_data
)

for table in ("customers", "products", "orders", "order_items"):
    count = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count}")

# Commit changes and close connection
connection.commit()
connection.close()