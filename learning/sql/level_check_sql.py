import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE customers (customer_id INTEGER, name TEXT);
CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_date TEXT, amount REAL);
INSERT INTO customers VALUES (1,'Anna'),(2,'Ben'),(3,'Chloe');
INSERT INTO orders VALUES
  (10,1,'20260105',100),(11,1,'20260120',250),(12,2,'20260110',80),
  (13,1,'20260131',40),(14,2,'20260215',300);
""")
# run a query like this:
for row in conn.execute("SELECT 1"):
    print(row)

for row in conn.execute("SELECT customer_id, SUM(amount) FROM orders GROUP BY customer_id"):
    print(row)

for row in conn.execute("SELECT customer_id, SUM(amount) FROM orders GROUP BY customer_id HAVING SUM(amount)>380"):
    print(row)

for row in conn.execute("SELECT o.customer_id, o.name, COUNT(c.order_id) FROM orders c RIGHT JOIN customers o ON c.customer_id = o.customer_id GROUP BY o.customer_id"):
    print(row)

print("")
print("")

for one in conn.execute("SELECT c.customer_id, c.name, COUNT(o.order_id) FROM customers c LEFT JOIN orders o ON c.customer_id=o.customer_id GROUP BY c.customer_id, c.name"):
    print(one)