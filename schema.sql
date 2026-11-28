CREATE TABLE tb_users
(
    id_user SERIAL PRIMARY KEY,
    name_user VARCHAR(100) NOT NULL,
    email_user VARCHAR(200) NOT NULL,
    create_at TIMESTAMPTZ DEFAULT now()
);