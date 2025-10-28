"""Inventory Management System - Safe and Clean Version"""

import json
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Add quantity of an item to the stock."""
    if logs is None:
        logs = []
    if not isinstance(item, str) or not isinstance(qty, (int, float)):
        logging.warning("Invalid input: item='%s', qty='%s'", item, qty)
        return
    if qty < 0:
        logging.warning("Cannot add negative quantity: %s", qty)
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %d of %s", qty, item)


def remove_item(item, qty):
    """Remove quantity of an item from the stock."""
    if not isinstance(qty, (int, float)) or qty <= 0:
        logging.warning("Invalid quantity for removal: %s", qty)
        return
    if item not in stock_data:
        logging.warning("Item '%s' not found in stock.", item)
        return
    if stock_data[item] < qty:
        logging.warning("Cannot remove %d of %s, only %d in stock.",
                        qty, item, stock_data[item])
        stock_data[item] = 0
    else:
        stock_data[item] -= qty

    if stock_data[item] == 0:
        del stock_data[item]
        logging.info("Item '%s' removed from stock.", item)


def get_qty(item):
    """Return quantity of a specific item."""
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """Load stock data from JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
        logging.info("Data loaded successfully.")
    except FileNotFoundError:
        logging.warning("No existing data file found, starting fresh.")
        stock_data = {}


def save_data(file="inventory.json"):
    """Save stock data to JSON file."""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)
    logging.info("Data saved successfully.")


def print_data():
    """Print all items in stock."""
    print("Items Report:")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return a list of items with quantity below the threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main program to manage the inventory."""
    add_item("apple", 10)
    add_item("orange", 5)
    add_item("banana", 2)
    add_item("grapes", 5)
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()


if __name__ == "__main__":
    main()
