DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
  order_id SERIAL PRIMARY KEY,
  customer_id INT NOT NULL,
  product_id INT NOT NULL,
  quantity INT NOT NULL,
  price INT NOT NULL,
  order_date DATE NOT NULL
);

DO $$
  BEGIN
    FOR i IN 1..1000 LOOP
      INSERT INTO orders (customer_id, product_id, quantity, price, order_date)
      VALUES (
        FLOOR(random() * 10) + 1,
        FLOOR(random() * 100) + 1,
        FLOOR(random() * 1000) + 1,
        FLOOR(random() * 100) * 10000,
        '2021-01-01'::DATE + FLOOR(random() * 30)::INT
      );
    END LOOP;
END $$;
