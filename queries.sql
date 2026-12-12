SELECT * FROM products WHERE price > 1000000;

SELECT * FROM users 
WHERE email ILIKE '%@meta.com'
ORDER BY name ASC
LIMIT 2;

SELECT
    u.name AS user_name,
    o.id AS order_id,
    o.total AS order_total,
    p.name AS product_name,
    p.price AS product_price,
    i.quantity
FROM order_items i
JOIN orders o ON i.order_id = o.id
JOIN products p ON i.product_id = p.id
JOIN users u ON o.user_id = u.id
ORDER BY o.total ASC;

SELECT
    u.name AS user_name,
    o.id AS order_id,
    o.total AS order_total,
    p.name AS product_name,
    p.price AS product_price,
    i.quantity,
    o.status AS order_status
FROM order_items i
JOIN orders o ON i.order_id = o.id
JOIN products p ON i.product_id = p.id
JOIN users u ON o.user_id = u.id
WHERE o.status = 'done'
ORDER BY o.total DESC
LIMIT 5;
