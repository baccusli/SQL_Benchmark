import sqlite3

WHERE_QUERY = """
SELECT customer_id, first_name, last_name, city
FROM customers
WHERE city = 'California';
"""

GROUP_BY_QUERY = """
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id;
"""

JOIN_QUERY = """
SELECT orders.order_id, products.name, order_items.quantity
FROM orders
JOIN order_items ON orders.order_id = order_items.order_id
JOIN products ON order_items.product_id = products.product_id;
"""