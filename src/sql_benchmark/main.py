from pathlib import Path
import sqlite3

from reslults import save_results
from sql_benchmark.benchmark.queries import GROUP_BY_QUERY, JOIN_QUERY, WHERE_QUERY
from sql_benchmark.database.schema import create_table
from sql_benchmark.database.data_generator import generate_data
from sql_benchmark.benchmark.runner import benchmark_query

# connection = sqlite3.connect("shop.db")

# # Foreign key support
# connection.execute("PRAGMA foreign_keys = ON;")

# create_table(connection)

# # Generate data using fixed seed for reproducibility
# customer_data, product_data, order_data, order_item_data = generate_data(
#     num_customers=100,
#     num_products=50,
#     num_orders=500,
#     seed=42
# )

# cursor = connection.cursor()

# # Insert data into the database
# cursor.executemany(
#     "INSERT INTO customers (first_name, last_name, city) VALUES (?, ?, ?)", customer_data
# )

# cursor.executemany(
#     "INSERT INTO products (name, price) VALUES (?, ?)", product_data
# )

# cursor.executemany(
#     "INSERT INTO orders (customer_id, total) VALUES (?, ?)", order_data
# )

# cursor.executemany(
#     "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)", order_item_data
# )

# for table in ("customers", "products", "orders", "order_items"):
#     count = connection.execute(
#         f"SELECT COUNT(*) FROM {table}"
#     ).fetchone()[0]

#     print(f"{table}: {count}")

# # Commit changes and close connection
# connection.commit()
# connection.close()

def main():
    database_sizes = [
        (100, 50, 500), # Small
        (1000, 200, 5000), # Medium
        (10000, 500, 50000), # Large
        (50000, 1000, 250000) # Very Large
    ]

    all_results = []

    for size in database_sizes:
        print(f"Benchmarking database size: Customers = {size[0]}, Products = {size[1]}, Orders = {size[2]}")
        Path("shop.db").unlink(missing_ok=True)
        connection = sqlite3.connect("shop.db")

        num_customers, num_products, num_orders = size

        # Foreign key support
        connection.execute("PRAGMA foreign_keys = ON;")

        create_table(connection)

        # Fixed seed for reproducibility
        customer_data, product_data, order_data, order_item_data = generate_data(
            num_customers,
            num_products,
            num_orders,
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

        connection.commit()

        results = {}

        results["WHERE"] = benchmark_query(connection, WHERE_QUERY)
        print("Finished WHERE query benchmark.")
        results["GROUP BY"] = benchmark_query(connection, GROUP_BY_QUERY)
        print("Finished GROUP BY query benchmark.")
        results["JOIN"] = benchmark_query(connection, JOIN_QUERY)
        print("Finished JOIN query benchmark.")

        connection.close()

        all_results.append({
            "customers": num_customers,
            "products": num_products,
            "orders": num_orders,
            "results": results
        })

    save_results(all_results, "results.csv")

if __name__ == "__main__":
    main()