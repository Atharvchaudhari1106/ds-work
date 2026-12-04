-- =============================================================================
-- SESSION 7: Aggregate Functions (Complete Self-Contained Script)
-- Coursework / Assignment Submission
-- Database: tiffin_orders.db
-- =============================================================================

-- -----------------------------------------------------------------------------
-- SETUP: Create and Populate tiffin_orders
-- -----------------------------------------------------------------------------
DROP TABLE IF EXISTS tiffin_orders;

CREATE TABLE tiffin_orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    meal_type VARCHAR(50) NOT NULL,
    quantity INT NOT NULL,
    price_inr DECIMAL(10, 2) NOT NULL,
    delivery_minutes INT NOT NULL,
    rating DECIMAL(3, 1),
    order_date DATE NOT NULL
);

INSERT INTO tiffin_orders (order_id, customer_name, meal_type, quantity, price_inr, delivery_minutes, rating, order_date) VALUES
(1,  'Aarav Mehta',    'Jain',          2, 180.00, 32, 4.8, '2026-02-03'),
(2,  'Priya Shah',     'Regular Veg',   1, 150.00, 45, 4.2, '2026-02-05'),
(3,  'Rohan Desai',    'Jain',          1, 180.00, 68, 4.0, '2026-02-08'),
(4,  'Sneha Patel',    'Special Thali', 3, 240.00, 28, 4.9, '2026-02-10'),
(5,  'Karan Joshi',    'Mini Thali',    2, 120.00, 72, 3.8, '2026-02-12'),
(6,  'Diya Jain',      'Jain',          2, 190.00, 38, 4.6, '2026-02-14'),
(7,  'Vikram Rao',     'Regular Veg',   1, 150.00, 25, 4.5, '2026-02-18'),
(8,  'Neha Kapoor',    'Jain',          3, 180.00, 41, 4.7, '2026-02-24'),
(9,  'Ananya Iyer',    'Special Thali', 1, 250.00, 65, 3.5, '2026-02-26'),
(10, 'Siddharth Nair', 'Mini Thali',    2, 120.00, 30, 4.3, '2026-01-27'),
(11, 'Meera Parekh',   'Jain',          1, 185.00, 35, 4.4, '2026-01-29'),
(12, 'Arjun Verma',    'Regular Veg',   2, 160.00, 52, 4.1, '2026-03-03');

-- -----------------------------------------------------------------------------
-- TASK 3 (Step 1): Safe UPDATE — Pre-check SELECT with identical WHERE clause
-- -----------------------------------------------------------------------------
SELECT order_id, customer_name, meal_type, delivery_minutes, rating
FROM tiffin_orders
WHERE delivery_minutes > 60;

UPDATE tiffin_orders
SET rating = NULL
WHERE delivery_minutes > 60;

-- Query 1: COUNT(*) vs COUNT(rating)
SELECT
    COUNT(*) AS total_orders,
    COUNT(rating) AS rated_orders
FROM tiffin_orders;

-- Result:
-- total_orders = 12
-- rated_orders = 9

-- -----------------------------------------------------------------------------
-- TASK 4 (Step 2): Overall KPI Summary Across All Orders
-- -----------------------------------------------------------------------------
SELECT
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(price_inr), 2) AS avg_price_inr,
    MIN(delivery_minutes) AS fastest_min,
    MAX(delivery_minutes) AS slowest_min
FROM tiffin_orders;

-- Result Row:
-- revenue_inr = 3715.00 | avg_price_inr = 175.42 | fastest_min = 25 | slowest_min = 72

-- -----------------------------------------------------------------------------
-- TASK 1 (Step 3): NULL Handling Query
-- -----------------------------------------------------------------------------
SELECT
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(COALESCE(rating, 0)), 2) AS avg_rating_null_as_zero,
    COUNT(*) - COUNT(rating) AS unrated_orders
FROM tiffin_orders;

-- Result & Confirmation:
-- avg_rating = 4.50 | avg_rating_null_as_zero = 3.38 | unrated_orders = 3
-- Confirmed: unrated_orders (3) = total_orders (12) - rated_orders (9)

-- -----------------------------------------------------------------------------
-- TASK 2 (Step 4): Business Report — Jain Meals Ordered in February 2026 Only
-- Constraint: Uses WHERE with BETWEEN (no GROUP BY)
-- -----------------------------------------------------------------------------
SELECT
    COUNT(*) AS jain_total_orders,
    SUM(quantity * price_inr) AS jain_revenue_inr,
    ROUND(AVG(rating), 2) AS jain_avg_rating,
    MAX(delivery_minutes) AS jain_slowest_min
FROM tiffin_orders
WHERE meal_type = 'Jain'
  AND order_date BETWEEN '2026-02-01' AND '2026-02-28';

-- Result Row:
-- jain_total_orders = 4 | jain_revenue_inr = 1460.00 | jain_avg_rating = 4.70 | jain_slowest_min = 68
