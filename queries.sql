-- 1. Pending transfers older than 1 hour

SELECT
    transfers.id,
    customers.name AS customer_name,
    recipients.name AS recipient_name,
    transfers.amount,
    transfers.fee,
    transfers.status,
    transfers.created_at
FROM transfers
JOIN customers
    ON transfers.customer_id = customers.id
JOIN recipients
    ON transfers.recipient_id = recipients.id
WHERE transfers.status = 'PENDING'
AND transfers.created_at < datetime('now', '-1 hour');

-- 2. Total transfer amounts and fees per customer this month

SELECT
    customers.name,
    SUM(transfers.amount) AS total_amount,
    SUM(transfers.fee) AS total_fees
FROM customers
JOIN transfers
    ON customers.id = transfers.customer_id
WHERE strftime('%Y-%m', transfers.created_at) = strftime('%Y-%m', 'now')
GROUP BY customers.id, customers.name
ORDER BY total_amount DESC;

-- 3. Customers who have never sent a transfer

SELECT
    customers.id,
    customers.name,
    customers.email
FROM customers
LEFT JOIN transfers
    ON customers.id = transfers.customer_id
WHERE transfers.id IS NULL;

