-- SQL QUERIES FOR E-COMMERCE CUSTOMER SEGMENTATION
-- Database: ecommerce.db (SQLite)
-- Tables: transactions, customers, customer_rfm

-- ============================================================================
-- 1. BASIC DATA EXPLORATION
-- ============================================================================

-- View transaction table structure
SELECT * FROM transactions LIMIT 5;

-- View customer table structure
SELECT * FROM customers LIMIT 5;

-- Count total records
SELECT 
    (SELECT COUNT(*) FROM transactions) AS total_transactions,
    (SELECT COUNT(*) FROM customers) AS total_customers;


-- ============================================================================
-- 2. REVENUE ANALYSIS
-- ============================================================================

-- Total revenue and average order value
SELECT 
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS avg_order_value,
    MIN(total_amount) AS min_order,
    MAX(total_amount) AS max_order
FROM transactions;

-- Revenue by product category
SELECT 
    product_category,
    COUNT(*) AS num_transactions,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS avg_revenue,
    ROUND(SUM(total_amount) * 100.0 / (SELECT SUM(total_amount) FROM transactions), 2) AS revenue_percentage
FROM transactions
GROUP BY product_category
ORDER BY total_revenue DESC;

-- Top 10 revenue-generating customers
SELECT 
    t.customer_id,
    c.age,
    c.gender,
    c.country,
    COUNT(*) AS num_purchases,
    SUM(t.total_amount) AS total_spent,
    AVG(t.total_amount) AS avg_order_value
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
GROUP BY t.customer_id, c.age, c.gender, c.country
ORDER BY total_spent DESC
LIMIT 10;


-- ============================================================================
-- 3. CUSTOMER BEHAVIOR ANALYSIS
-- ============================================================================

-- Customer purchase frequency distribution
SELECT 
    purchase_count,
    COUNT(*) AS num_customers
FROM (
    SELECT 
        customer_id,
        COUNT(*) AS purchase_count
    FROM transactions
    GROUP BY customer_id
)
GROUP BY purchase_count
ORDER BY purchase_count;

-- Average metrics by customer demographics
SELECT 
    c.country,
    COUNT(DISTINCT c.customer_id) AS num_customers,
    AVG(purchase_stats.num_purchases) AS avg_purchases,
    AVG(purchase_stats.total_spent) AS avg_lifetime_value
FROM customers c
LEFT JOIN (
    SELECT 
        customer_id,
        COUNT(*) AS num_purchases,
        SUM(total_amount) AS total_spent
    FROM transactions
    GROUP BY customer_id
) purchase_stats ON c.customer_id = purchase_stats.customer_id
GROUP BY c.country
ORDER BY avg_lifetime_value DESC;

-- Customer engagement by age group
SELECT 
    CASE 
        WHEN c.age < 25 THEN '18-24'
        WHEN c.age < 35 THEN '25-34'
        WHEN c.age < 45 THEN '35-44'
        WHEN c.age < 55 THEN '45-54'
        ELSE '55+'
    END AS age_group,
    COUNT(DISTINCT c.customer_id) AS num_customers,
    AVG(purchase_stats.num_purchases) AS avg_purchases,
    AVG(purchase_stats.total_spent) AS avg_spent
FROM customers c
LEFT JOIN (
    SELECT customer_id, COUNT(*) AS num_purchases, SUM(total_amount) AS total_spent
    FROM transactions
    GROUP BY customer_id
) purchase_stats ON c.customer_id = purchase_stats.customer_id
GROUP BY age_group
ORDER BY age_group;


-- ============================================================================
-- 4. TEMPORAL ANALYSIS
-- ============================================================================

-- Monthly revenue trend
SELECT 
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS num_transactions,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(total_amount) AS monthly_revenue,
    AVG(total_amount) AS avg_order_value
FROM transactions
GROUP BY month
ORDER BY month;

-- Day of week analysis
SELECT 
    CASE CAST(strftime('%w', transaction_date) AS INTEGER)
        WHEN 0 THEN 'Sunday'
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
    END AS day_of_week,
    COUNT(*) AS num_transactions,
    SUM(total_amount) AS total_revenue
FROM transactions
GROUP BY CAST(strftime('%w', transaction_date) AS INTEGER)
ORDER BY CAST(strftime('%w', transaction_date) AS INTEGER);

-- Hour of day pattern (if time is included)
SELECT 
    strftime('%H', transaction_date) AS hour,
    COUNT(*) AS num_transactions,
    SUM(total_amount) AS revenue
FROM transactions
GROUP BY hour
ORDER BY hour;


-- ============================================================================
-- 5. RFM ANALYSIS (Recency, Frequency, Monetary)
-- ============================================================================

-- Calculate RFM metrics for all customers
SELECT 
    customer_id,
    julianday('2024-11-07') - julianday(MAX(transaction_date)) AS recency,
    COUNT(*) AS frequency,
    SUM(total_amount) AS monetary,
    AVG(total_amount) AS avg_order_value
FROM transactions
GROUP BY customer_id
ORDER BY monetary DESC;

-- RFM scoring (1-5 scale for each metric)
WITH rfm_base AS (
    SELECT 
        customer_id,
        julianday('2024-11-07') - julianday(MAX(transaction_date)) AS recency,
        COUNT(*) AS frequency,
        SUM(total_amount) AS monetary
    FROM transactions
    GROUP BY customer_id
),
rfm_percentiles AS (
    SELECT 
        customer_id,
        recency,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM rfm_base
)
SELECT 
    customer_id,
    recency,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    (r_score + f_score + m_score) AS rfm_total_score,
    (r_score || f_score || m_score) AS rfm_segment
FROM rfm_percentiles
ORDER BY rfm_total_score DESC;


-- ============================================================================
-- 6. PRODUCT ANALYSIS
-- ============================================================================

-- Most popular products by quantity sold
SELECT 
    product_category,
    SUM(quantity) AS total_quantity_sold,
    COUNT(*) AS num_orders,
    AVG(unit_price) AS avg_unit_price
FROM transactions
GROUP BY product_category
ORDER BY total_quantity_sold DESC;

-- Cross-category purchase patterns
SELECT 
    t1.product_category AS category1,
    t2.product_category AS category2,
    COUNT(DISTINCT t1.customer_id) AS num_customers
FROM transactions t1
JOIN transactions t2 ON t1.customer_id = t2.customer_id AND t1.product_category < t2.product_category
GROUP BY t1.product_category, t2.product_category
ORDER BY num_customers DESC
LIMIT 10;


-- ============================================================================
-- 7. PAYMENT METHOD ANALYSIS
-- ============================================================================

-- Revenue by payment method
SELECT 
    payment_method,
    COUNT(*) AS num_transactions,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS avg_transaction,
    ROUND(SUM(total_amount) * 100.0 / (SELECT SUM(total_amount) FROM transactions), 2) AS revenue_percentage
FROM transactions
GROUP BY payment_method
ORDER BY total_revenue DESC;

-- Discount usage analysis
SELECT 
    discount_applied,
    COUNT(*) AS num_transactions,
    AVG(total_amount) AS avg_order_value,
    SUM(total_amount) AS total_revenue
FROM transactions
GROUP BY discount_applied;


-- ============================================================================
-- 8. CUSTOMER LIFETIME VALUE (CLV) ANALYSIS
-- ============================================================================

-- Customer Lifetime Value with time span
SELECT 
    t.customer_id,
    c.registration_date,
    MIN(t.transaction_date) AS first_purchase,
    MAX(t.transaction_date) AS last_purchase,
    COUNT(*) AS total_purchases,
    SUM(t.total_amount) AS total_clv,
    AVG(t.total_amount) AS avg_order_value,
    julianday(MAX(t.transaction_date)) - julianday(MIN(t.transaction_date)) AS customer_lifetime_days
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
GROUP BY t.customer_id, c.registration_date
ORDER BY total_clv DESC
LIMIT 20;


-- ============================================================================
-- 9. COHORT ANALYSIS
-- ============================================================================

-- Monthly cohort analysis
WITH customer_cohorts AS (
    SELECT 
        customer_id,
        strftime('%Y-%m', MIN(transaction_date)) AS cohort_month
    FROM transactions
    GROUP BY customer_id
)
SELECT 
    cc.cohort_month,
    strftime('%Y-%m', t.transaction_date) AS transaction_month,
    COUNT(DISTINCT t.customer_id) AS num_customers,
    SUM(t.total_amount) AS cohort_revenue
FROM customer_cohorts cc
JOIN transactions t ON cc.customer_id = t.customer_id
GROUP BY cc.cohort_month, transaction_month
ORDER BY cc.cohort_month, transaction_month;


-- ============================================================================
-- 10. ADVANCED CUSTOMER SEGMENTATION QUERIES
-- ============================================================================

-- Active vs. Inactive customers (last 90 days)
SELECT 
    CASE 
        WHEN julianday('2024-11-07') - julianday(MAX(transaction_date)) <= 90 THEN 'Active'
        ELSE 'Inactive'
    END AS customer_status,
    COUNT(DISTINCT customer_id) AS num_customers,
    AVG(total_spent) AS avg_total_spent
FROM (
    SELECT 
        customer_id,
        MAX(transaction_date) AS last_purchase,
        SUM(total_amount) AS total_spent
    FROM transactions
    GROUP BY customer_id
)
GROUP BY customer_status;

-- High-value customer identification
SELECT 
    t.customer_id,
    c.age,
    c.gender,
    c.country,
    COUNT(*) AS num_purchases,
    SUM(t.total_amount) AS total_spent,
    AVG(t.total_amount) AS avg_order_value,
    CASE 
        WHEN SUM(t.total_amount) > 1000 AND COUNT(*) > 10 THEN 'VIP'
        WHEN SUM(t.total_amount) > 500 THEN 'High Value'
        WHEN COUNT(*) > 5 THEN 'Frequent Buyer'
        ELSE 'Regular'
    END AS customer_tier
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
GROUP BY t.customer_id, c.age, c.gender, c.country
ORDER BY total_spent DESC;


-- ============================================================================
-- 11. PERFORMANCE METRICS
-- ============================================================================

-- Overall business metrics dashboard
SELECT 
    'Total Customers' AS metric,
    COUNT(DISTINCT customer_id) AS value
FROM transactions
UNION ALL
SELECT 
    'Total Transactions',
    COUNT(*)
FROM transactions
UNION ALL
SELECT 
    'Total Revenue',
    CAST(SUM(total_amount) AS INTEGER)
FROM transactions
UNION ALL
SELECT 
    'Avg Order Value',
    CAST(AVG(total_amount) AS INTEGER)
FROM transactions
UNION ALL
SELECT 
    'Avg Orders per Customer',
    CAST(COUNT(*) * 1.0 / COUNT(DISTINCT customer_id) AS INTEGER)
FROM transactions;


-- ============================================================================
-- END OF QUERIES
-- ============================================================================
