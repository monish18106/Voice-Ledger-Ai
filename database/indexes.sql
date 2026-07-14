-- =====================================================
-- VoiceLedger AI Database Indexes
-- PostgreSQL / Supabase
-- =====================================================

-- =====================================================
-- CUSTOMERS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_customers_name
ON customers(name);


-- =====================================================
-- PRODUCTS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_products_name
ON products(name);

CREATE INDEX IF NOT EXISTS idx_products_supplier
ON products(supplier_id);


-- =====================================================
-- ORDERS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_orders_customer
ON orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_orders_status
ON orders(status);

CREATE INDEX IF NOT EXISTS idx_orders_date
ON orders(order_date);


-- =====================================================
-- ORDER ITEMS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_order_items_order
ON order_items(order_id);

CREATE INDEX IF NOT EXISTS idx_order_items_product
ON order_items(product_id);


-- =====================================================
-- RETURNS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_returns_order
ON returns(order_id);

CREATE INDEX IF NOT EXISTS idx_returns_product
ON returns(product_id);


-- =====================================================
-- TRANSACTIONS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_transactions_product
ON transactions(product_id);

CREATE INDEX IF NOT EXISTS idx_transactions_type
ON transactions(transaction_type);


-- =====================================================
-- AUDIT LOGS
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_audit_user
ON audit_logs(user_id);

CREATE INDEX IF NOT EXISTS idx_audit_created
ON audit_logs(created_at);

-- =====================================================
-- CALLS
-- =====================================================

CREATE INDEX idx_calls_customer
ON calls(customer_id);

CREATE INDEX idx_calls_status
ON calls(call_status);

CREATE INDEX idx_calls_start_time
ON calls(start_time);

CREATE INDEX idx_calls_provider
ON calls(provider_name);