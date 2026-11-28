SELECT * FROM tb_product WHERE price_product > 1000000

SELECT * FROM tb_users 
WHERE email_user ILIKE '%@meta.com'
ORDER BY name_user ASC
LIMIT 2

SELECT u.name_user, o.id_order, o.total_order, p.name_product, p.price_product, i.quantity, o.status_order
FROM tb_order_items i
JOIN tb_orders o
ON i.order_id = o.id_order
JOIN tb_product p
ON i.product_id = p.id_product
JOIN tb_users u
ON o.user_order = u.id_user
ORDER BY o.total_order ASC

SELECT u.name_user, o.id_order, o.total_order, p.name_product, p.price_product, i.quantity, o.status_order
FROM tb_order_items i
JOIN tb_orders o
ON i.order_id = o.id_order
JOIN tb_product p
ON i.product_id = p.id_product
JOIN tb_users u
ON o.user_order = u.id_user
WHERE o.status_order = 'done'
ORDER BY o.total_order DESC
LIMIT 5
