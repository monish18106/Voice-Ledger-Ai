-- =====================================================
-- VoiceLedger AI Database Views
-- PostgreSQL / Supabase
-- =====================================================

-- =====================================================
-- LOW STOCK PRODUCTS VIEW
-- =====================================================

CREATE OR REPLACE VIEW low_stock_products AS

SELECT
    p.id,
    p.sku,
    p.name,
    i.quantity_available,
    i.minimum_stock,
    i.reorder_level,
    i.warehouse_location

FROM products p

JOIN inventory i
    ON p.id = i.product_id

WHERE i.quantity_available <= i.reorder_level;


-- =====================================================
-- PENDING ORDERS VIEW
-- =====================================================

CREATE OR REPLACE VIEW pending_orders AS

SELECT
    id,
    customer_id,
    order_number,
    order_date,
    delivery_date,
    status,
    total_amount,
    notes,
    created_at,
    updated_at

FROM orders

WHERE status = 'pending';


-- =====================================================
-- TODAY'S ORDERS VIEW
-- =====================================================

CREATE OR REPLACE VIEW todays_orders AS

SELECT
    id,
    customer_id,
    order_number,
    order_date,
    delivery_date,
    status,
    total_amount,
    notes,
    created_at,
    updated_at

FROM orders

WHERE DATE(order_date) = CURRENT_DATE;


-- =====================================================
-- TODAY'S REVENUE VIEW
-- =====================================================

CREATE OR REPLACE VIEW todays_revenue AS

SELECT
    COALESCE(SUM(total_amount), 0) AS revenue

FROM orders

WHERE
    status = 'completed'
    AND DATE(order_date) = CURRENT_DATE;