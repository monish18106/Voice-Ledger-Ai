-- =====================================================
-- DEVELOPMENT SEED DATA
-- =====================================================

-- Default Owner Account
INSERT INTO users (
    full_name,
    email,
    password_hash,
    role
)
VALUES (
    'System Administrator',
    'admin@voiceledger.ai',
    '<GENERATED_BCRYPT_HASH>',
    'owner'
);

-- Sample Supplier
INSERT INTO suppliers (
    name,
    phone,
    email
)
VALUES (
    'ABC Traders',
    '9876543210',
    'abc@traders.com'
);

-- Sample Customer
INSERT INTO customers (
    name,
    phone
)
VALUES (
    'John Hardware',
    '9999999999'
);