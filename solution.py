import sqlite3
import pandas as pd

DB_FILE = "data.db"

def run_sql_solution():
    conn = sqlite3.connect(DB_FILE)
    query = """
    SELECT 
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        CAST(SUM(oi.quantity * i.unit_price) AS INTEGER) AS total_amount
    FROM customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN items i ON oi.item_id = i.item_id
    GROUP BY c.customer_id, customer_name
    HAVING SUM(oi.quantity) > 0
    ORDER BY total_amount DESC;
    """
    df1 = pd.read_sql_query(query, conn)
    conn.close()

    df1.to_csv("output_sql.csv", sep=";", index=False)
    return df1

def run_pandas_solution():
    conn = sqlite3.connect(DB_FILE)

    customers = pd.read_sql_query("SELECT * FROM customers", conn)
    orders = pd.read_sql_query("SELECT * FROM orders", conn)
    order_items = pd.read_sql_query("SELECT * FROM order_items", conn)
    items = pd.read_sql_query("SELECT * FROM items", conn)
    conn.close()

    df = customers.merge(orders, on="customer_id", how="inner") \
                  .merge(order_items, on="order_id", how="inner") \
                  .merge(items, on="item_id", how="inner")

    df2 = df.groupby(
        ["customer_id", df["first_name"] + " " + df["last_name"]]
    ).agg(
        total_amount=pd.NamedAgg(
            column="unit_price",
            aggfunc=lambda x: int((df.loc[x.index, "quantity"] * x).sum())
        ),
        total_quantity=pd.NamedAgg(column="quantity", aggfunc="sum")
    ).reset_index()

    df2 = df2[df2["total_quantity"] > 0].drop(columns=["total_quantity"])
    df2 = df2.sort_values("total_amount", ascending=False)

    df2.to_csv("output_pandas.csv", sep=";", index=False)
    return df2

if __name__ == "__main__":
    run_sql_solution()
    run_pandas_solution()
