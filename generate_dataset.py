"""
Sample Retail Sales Dataset Generator
-------------------------------------
Generates a realistic retail sales CSV dataset (`data/retail_sales_sample.csv`)
with 150+ records covering 12 months, multiple product categories, products,
and sales regions. Also includes a few intentional duplicate rows and missing
`Total Sales` values to demonstrate automated data cleaning during analysis.
"""

from pathlib import Path
import random
from datetime import datetime, timedelta
import pandas as pd


def generate_retail_dataset(output_path: Path, seed: int = 42) -> pd.DataFrame:
    """Create and save a sample retail sales dataset with >= 100 records."""
    random.seed(seed)

    # Product catalog: (Product Name, Product Category, Unit Price)
    catalog = [
        ("Wireless Bluetooth Headphones", "Electronics", 2499.0),
        ("Smart Fitness Watch", "Electronics", 3999.0),
        ("USB-C Fast Charger 65W", "Electronics", 1299.0),
        ("Mechanical Gaming Keyboard", "Electronics", 3499.0),
        ("Portable SSD 1TB", "Electronics", 6999.0),
        ("Stainless Steel Electric Kettle", "Home & Kitchen", 1599.0),
        ("Non-Stick Cookware Set", "Home & Kitchen", 2899.0),
        ("Air Purifier Compact", "Home & Kitchen", 7499.0),
        ("Insulated Vacuum Flask", "Home & Kitchen", 799.0),
        ("Men's Classic Cotton Polo", "Fashion & Apparel", 899.0),
        ("Running Sneakers Pro", "Fashion & Apparel", 3299.0),
        ("Laptop Backpack Water-Resistant", "Fashion & Apparel", 1799.0),
        ("Polarized UV Sunglasses", "Fashion & Apparel", 1199.0),
        ("Ergonomic Desk Organizer", "Stationery & Office", 649.0),
        ("Premium Executive Notebook", "Stationery & Office", 349.0),
        ("LED Desk Lamp Touch Control", "Stationery & Office", 1399.0),
    ]

    regions = ["North", "South", "East", "West"]
    # Monthly weights to create realistic seasonal highs (Oct-Dec) and lows (Feb-Mar)
    month_record_counts = {
        1: 11,
        2: 9,
        3: 10,
        4: 11,
        5: 12,
        6: 12,
        7: 11,
        8: 12,
        9: 13,
        10: 15,
        11: 17,
        12: 17,
    }

    rows = []
    order_counter = 1001
    year = 2025

    for month, count in month_record_counts.items():
        # Determine days in month
        if month == 12:
            next_month = datetime(year + 1, 1, 1)
        else:
            next_month = datetime(year, month + 1, 1)
        days_in_month = (next_month - datetime(year, month, 1)).days

        for _ in range(count):
            day = random.randint(1, days_in_month)
            order_date = datetime(year, month, day).strftime("%Y-%m-%d")
            product_name, category, unit_price = random.choice(catalog)
            region = random.choices(regions, weights=[0.28, 0.27, 0.20, 0.25], k=1)[0]

            # Festive months tend to have slightly larger quantities
            max_qty = 8 if month in (10, 11, 12) else 5
            quantity = random.randint(1, max_qty)
            total_sales = round(quantity * unit_price, 2)

            rows.append(
                {
                    "Order ID": f"ORD-{order_counter}",
                    "Order Date": order_date,
                    "Product Name": product_name,
                    "Product Category": category,
                    "Quantity Sold": quantity,
                    "Unit Price": unit_price,
                    "Total Sales": total_sales,
                    "Region": region,
                }
            )
            order_counter += 1

    # Shuffle order dates slightly while keeping Order IDs meaningful, then sort by date
    df = pd.DataFrame(rows).sort_values("Order Date").reset_index(drop=True)

    # Introduce 3 missing Total Sales values (cleanable via Quantity Sold * Unit Price)
    for idx in [12, 58, 104]:
        if idx < len(df):
            df.loc[idx, "Total Sales"] = None

    # Introduce 3 intentional duplicate rows to demonstrate deduplication
    duplicates = df.iloc[[5, 42, 88]].copy()
    df = pd.concat([df, duplicates], ignore_index=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    csv_path = project_root / "data" / "retail_sales_sample.csv"
    dataset = generate_retail_dataset(csv_path)
    print(f"Generated {len(dataset)} rows at {csv_path}")
