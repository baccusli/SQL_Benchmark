import random
import sqlite3

from .data import FIRST_NAMES, LAST_NAMES, CITIES, BRANDS, PRODUCT_ADJECTIVES, PRODUCT_TYPES

def generate_data(
        num_customers,
        num_products,
        num_orders,
        seed
):

    rng = random.Random(seed)

    max_unique_customers = len(FIRST_NAMES) * len(LAST_NAMES) * len(CITIES)

    if num_customers > max_unique_customers:
        raise ValueError(f"Requested {num_customers} unique customers, but only {max_unique_customers} combinations exist.")

    customers = []
    unique_customers = set()

    while len(customers) < num_customers:
        customer = (
            rng.choice(FIRST_NAMES),
            rng.choice(LAST_NAMES),
            rng.choice(CITIES)
        )
        
        if customer not in unique_customers:
            unique_customers.add(customer)
            customers.append(customer)

    products = []
    unique_products = set()

    while len(products) < num_products:
        product = (
            rng.choice(BRANDS) + " " + rng.choice(PRODUCT_ADJECTIVES) + " " + rng.choice(PRODUCT_TYPES)
        )

        if product not in unique_products:
            unique_products.add(product)
            products.append(product, rng.randint(1000, 3276800))