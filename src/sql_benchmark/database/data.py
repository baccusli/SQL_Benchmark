import random
import sqlite3

from .data import first_names, last_names, cities

def generate_data(
        num_customers,
        num_products,
        num_orders,
        seed
):

    rng = random.Random(seed)

    customers = [(
        rng.choice(first_names),
        rng.choice(last_names),
        rng.choice(cities)
    ) for _ in range(num_customers)]