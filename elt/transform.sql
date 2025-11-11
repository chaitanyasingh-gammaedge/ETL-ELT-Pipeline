CREATE TABLE customers_raw_clean AS
SELECT
    customer_id,
    product_id,
    sales_amount,
    quantity,
    discount,
    (sales_amount - discount) AS net_sales,
    CASE
        WHEN quantity > 10 THEN 'Bulk Buyer'
        WHEN quantity BETWEEN 5 AND 10 THEN 'Regular Buyer'
        ELSE 'Occasional Buyer'
    END AS buyer_type
FROM customers_raw
WHERE sales_amount > 0;


SELECT COUNT(*) FROM customers_raw_clean;
SELECT * FROM customers_raw_clean LIMIT 10;
