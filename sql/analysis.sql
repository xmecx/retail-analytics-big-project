-- Загальний дохід
SELECT
  SUM(p.price * s.quantity) AS total_revenue
FROM sales s
JOIN products p 
ON s.product_id = p.product_id;

-- Дохід по містах
SELECT
  c.city,
  SUM(p.price * s.quantity) AS revenue
FROM sales s
JOIN customers c
  ON s.customer_id = c.customer_id
JOIN products p
  ON s.product_id = p.product_id
GROUP BY c.city
ORDER BY revenue DESC;

-- Найбільший дохід по категоріям
SELECT
   p.category,
   SUM(p.price * s.quantity) AS revenue
FROM sales s 
JOIN products p 
   ON s.product_id = p.product_id 
GROUP BY p.category
ORDER BY revenue DESC;

-- Топ продукт за доходом
SELECT
   p.product,
   SUM(p.price * s.quantity) AS revenue
FROM sales s 
JOIN products p 
   ON s.product_id = p.product_id 
GROUP BY p.product
ORDER BY revenue DESC;

-- Середній чек по містах
SELECT
    c.city,
    SUM(p.price * s.quantity) AS revenue,
    AVG(p.price * s.quantity) AS avg_check
FROM sales s 
JOIN customers c 
    ON s.customer_id = c.customer_id
JOIN products p 
    ON s.product_id = p.product_id
GROUP BY c.city
ORDER BY avg_check DESC

