CREATE TABLE tb_users
(
    id_user SERIAL PRIMARY KEY,
    name_user VARCHAR(100) NOT NULL,
    email_user VARCHAR(200) NOT NULL,
    create_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE tb_category
(
    id_category SERIAL PRIMARY KEY ,
    name_category VARCHAR(100) NOT NULL,
    create_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE tb_product
(
    id_product SERIAL PRIMARY KEY,
	category_product INT NOT NULL,
    name_product VARCHAR(100) NOT NULL,
    price_product NUMERIC(15, 2) NOT NULL,
    create_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE tb_orders
(
    id_order SERIAL PRIMARY KEY,
	user_order INT NOT NULL,
    total_order NUMERIC(15, 2) NOT NULL,
    status_order VARCHAR(50) NOT NULL,
    order_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE tb_order_items
(
    id_item SERIAL PRIMARY KEY,
	order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL
);

ALTER TABLE tb_product
    ADD CONSTRAINT fk_product_category_product
    FOREIGN KEY (category_product)
    REFERENCES tb_category(id_category)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

ALTER TABLE tb_orders
    ADD CONSTRAINT fk_orders_user_order
    FOREIGN KEY (user_order)
    REFERENCES tb_users(id_user)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

ALTER TABLE tb_order_items
    ADD CONSTRAINT fk_order_items_order_id
    FOREIGN KEY (order_id)
    REFERENCES tb_orders(id_order)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;

    ALTER TABLE tb_order_items
    ADD CONSTRAINT fk_order_items_product_id
    FOREIGN KEY (product_id)
    REFERENCES tb_product(id_product)
    ON DELETE RESTRICT
    ON UPDATE CASCADE;	

ALTER TABLE tb_orders
	ALTER COLUMN status_order SET DEFAULT 'pending';

ALTER TABLE tb_orders
	ALTER COLUMN order_at SET NOT NULL;


