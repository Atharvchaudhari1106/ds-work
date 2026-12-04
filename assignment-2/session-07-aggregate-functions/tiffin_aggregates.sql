-- =============================================================================
-- SESSION 7: Aggregate Functions (tiffin_aggregates.sql)
-- Table: tiffin_orders (after setting rating = NULL WHERE delivery_minutes > 60)
-- =============================================================================

-- -----------------------------------------------------------------------------
-- QUERY 1: Order Counts (Total vs. Rated Orders)
-- -----------------------------------------------------------------------------
SELECT
    COUNT(*) AS total_orders,
    COUNT(rating) AS rated_orders
FROM tiffin_orders;

-- Result:
-- total_orders = 12
-- rated_orders = 9

-- -----------------------------------------------------------------------------
-- QUERY 2: Overall KPI Summary Across All Orders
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
-- QUERY 3: NULL Handling Comparison on Ratings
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
-- QUERY 4: Business Report — Jain Meals Ordered in February 2026 Only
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
