
INSERT INTO tb_users (name_user, email_user) VALUES 
	('Andi', 	'andi@gmail.com'),
	('Susan',	'susan@gmail.com'),
	('Budi', 	'budi@gmail.com'),
	('Jack',	'jack@meta.com'),
	('Wahid',	'wahid@meta.com'),
	('Joko',	'Joko@micro.com'),
	('Bowo', 	'bowo@micro.com');

INSERT INTO tb_category (name_category) VALUES
	('Computer'),
	('Mobile'),
	('Accesories'),
	('Smarthome');

INSERT INTO tb_product (category_product, name_product, price_product) VALUES
	('1',	'Laptop Asus A1',		'12000999'),
	('2',	'Samsung Galaxy 17',	'4800945'),
	('1',	'Laptop Acer X12',		'15999999'),
	('3', 	'Cabel-C Robot M1',		'100100'),
	('4',	'CCTV Sec J112',		'150444'),
	('2',	'VIVO V22',				'4300050'),
	('3',	'Cabel-micro Robot J12','90454'),
	('4',	'SmartLock SDoor M20',	'220567');

INSERT INTO tb_orders (user_order, total_order, status_order) VALUES
	('1',	24001998,		'delivering'),
	('3',	14402835,		'done'),
	('2',	752220,			'pending'),
	('5',	4300050,		'done'),
	('7',	220567,			'pending'),
	('1',	542724,			'done'),
	('1',	150444,			'pending'),
	('6',	100100,			'cancelled'),
	('2',	15999999,		'delivering');

INSERT INTO tb_order_items (order_id, product_id, quantity) VALUES
	('1', '1', '2'),
	('2', '2', '3'),
	('3', '5', '5'),
	('4', '6', '1'),
	('5', '8', '1'),
	('6', '7', '6'),
	('7', '5', '1'),
	('8', '4', '1'),
	('9', '3', '1');
