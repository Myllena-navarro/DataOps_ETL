import duckdb

con = duckdb.connect("data/warehouse.db")

print("Faturamento por mês:")
print(con.execute("""
SELECT strftime(order_date, '%Y-%m') as mes,
       SUM(total_price) as faturamento
FROM analytics
GROUP BY mes
ORDER BY mes
""").fetchdf())

print("\nFaturamento por categoria:")
print(con.execute("""
SELECT category,
       SUM(total_price) as faturamento
FROM analytics
GROUP BY category
ORDER BY faturamento DESC
""").fetchdf())

print("\nPedidos por estado:")
print(con.execute("""
SELECT state,
       COUNT(DISTINCT order_id) as total_pedidos
FROM analytics
GROUP BY state
ORDER BY total_pedidos DESC
""").fetchdf())

print("\nTicket médio por cliente:")
print(con.execute("""
SELECT customer_id,
       AVG(total_price) as ticket_medio
FROM analytics
GROUP BY customer_id
ORDER BY ticket_medio DESC
LIMIT 10
""").fetchdf())

print("\nTop 10 produtos mais vendidos:")
print(con.execute("""
SELECT product_name,
       SUM(quantity) as total_vendido
FROM analytics
GROUP BY product_name
ORDER BY total_vendido DESC
LIMIT 10
""").fetchdf())