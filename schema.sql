CREATE TABLE users
(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(200) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE categories
(
    id SERIAL PRIMARY KEY ,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE products      
(   
    id SERIAL PRIMARY KEY,
	category_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(15, 2) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE orders
(
    id SERIAL PRIMARY KEY,
	user_id INT NOT NULL,
    total NUMERIC(15, 2) NOT NULL,
    status VARCHAR(50) NOT NULL,
    order_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE order_items
(
    id SERIAL PRIMARY KEY,
	order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL
);

ALTER TABLE products    
    ADD CONSTRAINT fk_product_category
    FOREIGN KEY (category_id)
    REFERENCES categories(id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

ALTER TABLE orders
    ADD CONSTRAINT fk_orders_user
    FOREIGN KEY (user_id)
    REFERENCES users(id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

ALTER TABLE order_items
    ADD CONSTRAINT fk_order_items_order_id
    FOREIGN KEY (order_id)
    REFERENCES orders(id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

    ALTER TABLE order_items
    ADD CONSTRAINT fk_order_items_product_id
    FOREIGN KEY (product_id)
    REFERENCES products(id)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;	

ALTER TABLE tb_orders
	ALTER COLUMN status_order SET DEFAULT 'pending';

ALTER TABLE tb_orders
	ALTER COLUMN order_at SET NOT NULL;


