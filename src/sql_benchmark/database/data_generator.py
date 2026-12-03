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

    max_unique_customers = len(first_names) * len(last_names) * len(cities)

    if num_customers > max_unique_customers:
        raise ValueError(f"Requested {num_customers} unique customers, but only {max_unique_customers} combinations exist.")

    customers = []
    unique_customers = set()

    while len(customers) < num_customers:
        customer = (
            rng.choice(first_names),
            rng.choice(last_names),
            rng.choice(cities)
        )
        if customer not in unique_customers:
            unique_customers.add(customer)
            customers.append(customer)