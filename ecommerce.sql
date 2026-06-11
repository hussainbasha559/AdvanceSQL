
-- Q1: How many total orders are in the table?
SELECT COUNT(*) AS total_orders
FROM orders;


-- Q2: What is the total revenue generated from all orders?
SELECT ROUND(SUM(revenue), 2) AS total_revenue
FROM orders;


-- Q3: List all Cancelled orders (order_id, product, city)
SELECT order_id, product, city
FROM orders
WHERE order_status = 'Cancelled';


-- Q4: Which city has the highest total revenue?
SELECT city, ROUND(SUM(revenue), 2) AS total_revenue
FROM orders
GROUP BY city
ORDER BY total_revenue DESC
LIMIT 1;


-- Q5: Average discount percentage per category
SELECT category, ROUND(AVG(discount_pct), 2) AS avg_discount
FROM orders
GROUP BY category
ORDER BY avg_discount DESC;


-- Q6: Which product was ordered the most (by total quantity)?
SELECT product, SUM(quantity) AS total_qty
FROM orders
GROUP BY product
ORDER BY total_qty DESC
LIMIT 1;


-- Q7: Orders where revenue is above the overall average
SELECT order_id, product, revenue
FROM orders
WHERE revenue > (SELECT AVG(revenue) FROM orders)
ORDER BY revenue DESC
LIMIT 10;


-- Q8: Payment methods used more than 80 times
SELECT payment_method, COUNT(*) AS usage_count
FROM orders
GROUP BY payment_method
HAVING COUNT(*) > 80
ORDER BY usage_count DESC;


-- Q9: How many orders were placed each year?
SELECT YEAR(order_date) AS year, COUNT(*) AS order_count
FROM orders
GROUP BY year
ORDER BY year;


-- Q10: Top 3 customers by total revenue
SELECT customer_id, ROUND(SUM(revenue), 2) AS total_revenue
FROM orders
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 3;