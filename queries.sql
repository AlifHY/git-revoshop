SELECT * FROM products WHERE price > 1000000;

SELECT * FROM users 
WHERE email ILIKE '%@meta.com'
ORDER BY name ASC
LIMIT 2;

SELECT u.name, o.id, o.total, p.name, p.price, i.quantity,
FROM order_items i
JOIN orders o
ON i.order_id = o.id
JOIN products p
ON i.product_id = p.id
JOIN users u
ON o.user_id = u.id
ORDER BY o.total ASC;

SELECT u.name, o.id, o.total, p.name, p.price, i.quantity, o.status
FROM order_items i
JOIN orders o
ON i.order_id = o.id
JOIN products p
ON i.product_id = p.id
JOIN users u
ON o.user_id = u.id
WHERE o.status_order = 'done'
ORDER BY o.total_order DESC
LIMIT 5;
