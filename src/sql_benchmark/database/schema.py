import sqlite3

def create_table(connection):
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        city TEXT NOT NULL,
        UNIQUE(first_name, last_name, city)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        total REAL NOT NULL CHECK (total >= 0),
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        price REAL NOT NULL CHECK (price >= 0)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL CHECK (quantity > 0),
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
    """)

    # customer_data = [
    #     ("Alan", "London"),
    #     ("Baccus", "Berlin"),
    #     ("Charles", "London"),
    #     ("Dennis", "New York"),
    #     ("Edsger", "Rotterdam")
    # ]

    # product_data = [
    #     ("Monitor", 25600),
    #     ("Keyboard", 12800)
    # ]

    # order_data = [
    #     (1, 25600),
    #     (2, 51200)
    # ]

    # order_item_data = [customer_data = [
    #     ("Alan", "London"),
    #     ("Baccus", "Berlin"),
    #     ("Charles", "London"),
    #     ("Dennis", "New York"),
    #     ("Edsger", "Rotterdam")
    # ]

    # product_data = [
    #     ("Monitor", 25600),
    #     ("Keyboard", 12800)
    # ]

    # order_data = [
    #     (1, 25600),
    #     (2, 51200)
    # ]

    # order_item_data = [
    #     (1, 1, 1),
    #     (2, 1, 2)
    # ]

    # cursor.executemany(
    #     "INSERT OR IGNORE INTO customers (name, city) VALUES (?, ?);", customer_data
    # )

    # cursor.executemany(
    #     "INSERT OR IGNORE INTO products (name, price) VALUES (?, ?);", product_data
    # )

    # cursor.execute("SELECT COUNT(*) FROM orders")

    # if (cursor.fetchone()[0] == 0):
    #     cursor.executemany(
    #         "INSERT INTO orders (customer_id, total) VALUES (?, ?);", order_data
    #     )

    #     cursor.executemany(
    #         "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?);", order_item_data
    #     )

    # cursor.execute("""
    # SELECT
    #     customers.name AS customer_name,
    #     orders.order_id,
    #     products.name AS product_name,
    #     order_items.quantity
    # FROM customers
    # JOIN orders ON customers.customer_id = orders.customer_id
    # JOIN order_items ON orders.order_id = order_items.order_id
    # JOIN products ON order_items.product_id = products.product_id;
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # cursor.execute("""
    # SELECT orders.order_id, orders.total AS total, customers.name AS customer_name
    # FROM orders
    # JOIN customers ON orders.customer_id = customers.customer_id
    # WHERE customers.city = 'London';
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # print("")

    # cursor.execute("""
    # SELECT
    #     customers.customer_id,
    #     customers.name AS customer_name,
    #     COUNT(orders.order_id) AS order_count
    # FROM customers
    # LEFT JOIN orders ON customers.customer_id = orders.customer_id
    # GROUP BY customers.customer_id, customer_name
    # ORDER BY order_count DESC;
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # connection.commit()
    # connection.close()
    #     (1, 1, 1),
    #     (2, 1, 2)
    # ]

    # cursor.executemany(
    #     "INSERT OR IGNORE INTO customers (name, city) VALUES (?, ?);", customer_data
    # )

    # cursor.executemany(
    #     "INSERT OR IGNORE INTO products (name, price) VALUES (?, ?);", product_data
    # )

    # cursor.execute("SELECT COUNT(*) FROM orders")

    # if (cursor.fetchone()[0] == 0):
    #     cursor.executemany(
    #         "INSERT INTO orders (customer_id, total) VALUES (?, ?);", order_data
    #     )

    #     cursor.executemany(
    #         "INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?);", order_item_data
    #     )

    # cursor.execute("""
    # SELECT
    #     customers.name AS customer_name,
    #     orders.order_id,
    #     products.name AS product_name,
    #     order_items.quantity
    # FROM customers
    # JOIN orders ON customers.customer_id = orders.customer_id
    # JOIN order_items ON orders.order_id = order_items.order_id
    # JOIN products ON order_items.product_id = products.product_id;
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # cursor.execute("""
    # SELECT orders.order_id, orders.total AS total, customers.name AS customer_name
    # FROM orders
    # JOIN customers ON orders.customer_id = customers.customer_id
    # WHERE customers.city = 'London';
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # print("")

    # cursor.execute("""
    # SELECT
    #     customers.customer_id,
    #     customers.name AS customer_name,
    #     COUNT(orders.order_id) AS order_count
    # FROM customers
    # LEFT JOIN orders ON customers.customer_id = orders.customer_id
    # GROUP BY customers.customer_id, customer_name
    # ORDER BY order_count DESC;
    # """)

    # for row in cursor.fetchall():
    #     print(row)

    # connection.commit()
    # connection.close()