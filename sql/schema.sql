-- budget tracker database schema
-- sqlite

-- enable foreign keys
PRAGMA foreign_keys = ON;

-- users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'employee' CHECK(role IN ('owner', 'accountant', 'ops_manager', 'employee')),
    is_active BOOLEAN NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- categories table
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE,
    type VARCHAR(10) NOT NULL CHECK(type IN ('income', 'expense')),
    description VARCHAR(200),
    icon VARCHAR(50),
    is_system BOOLEAN NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- vendors table
CREATE TABLE IF NOT EXISTS vendors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    contact_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    address VARCHAR(255),
    tax_id VARCHAR(20),
    category_id INTEGER REFERENCES categories(id),
    notes TEXT,
    is_active BOOLEAN NOT NULL DEFAULT 1,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- transactions table
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_date DATE NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK(amount > 0),
    type VARCHAR(10) NOT NULL CHECK(type IN ('income', 'expense')),
    category_id INTEGER REFERENCES categories(id),
    description VARCHAR(500),
    vendor_id INTEGER REFERENCES vendors(id),
    payment_method VARCHAR(30),
    currency VARCHAR(3) NOT NULL DEFAULT 'TRY',
    exchange_rate DECIMAL(10,4) NOT NULL DEFAULT 1.0000,
    amount_try DECIMAL(12,2) GENERATED ALWAYS AS (amount * exchange_rate) STORED,
    receipt_path VARCHAR(255),
    notes TEXT,
    user_id INTEGER REFERENCES users(id),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- budgets table
CREATE TABLE IF NOT EXISTS budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    month DATE NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK(amount >= 0),
    notes VARCHAR(200),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(category_id, month)
);

-- tags table
CREATE TABLE IF NOT EXISTS tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(30) NOT NULL UNIQUE,
    color VARCHAR(7),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- transaction_tags junction table
CREATE TABLE IF NOT EXISTS transaction_tags (
    transaction_id INTEGER NOT NULL REFERENCES transactions(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (transaction_id, tag_id)
);

-- alerts table
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type VARCHAR(30) NOT NULL,
    severity VARCHAR(10) NOT NULL CHECK(severity IN ('info', 'warning', 'critical')),
    message VARCHAR(500) NOT NULL,
    category_id INTEGER REFERENCES categories(id),
    is_read BOOLEAN NOT NULL DEFAULT 0,
    is_dismissed BOOLEAN NOT NULL DEFAULT 0,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- indexes
CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(transaction_date);
CREATE INDEX IF NOT EXISTS idx_transactions_category ON transactions(category_id);
CREATE INDEX IF NOT EXISTS idx_transactions_type ON transactions(type);
CREATE INDEX IF NOT EXISTS idx_transactions_user ON transactions(user_id);
CREATE INDEX IF NOT EXISTS idx_budgets_category_month ON budgets(category_id, month);
CREATE INDEX IF NOT EXISTS idx_alerts_unread ON alerts(is_read, created_at);

-- triggers for updated_at
CREATE TRIGGER IF NOT EXISTS update_users_timestamp 
    AFTER UPDATE ON users
BEGIN
    UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

CREATE TRIGGER IF NOT EXISTS update_transactions_timestamp 
    AFTER UPDATE ON transactions
BEGIN
    UPDATE transactions SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

CREATE TRIGGER IF NOT EXISTS update_budgets_timestamp 
    AFTER UPDATE ON budgets
BEGIN
    UPDATE budgets SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- default user
INSERT OR IGNORE INTO users (username, email, password_hash, full_name, role) VALUES
    ('admin', 'admin@company.com', '$2b$12$placeholder', 'System Admin', 'owner');

-- expense categories
INSERT OR IGNORE INTO categories (name, type, description, icon, is_system) VALUES
    ('Kira (Rent)', 'expense', 'Office and facility rent payments', '', 1),
    ('Personel (Payroll)', 'expense', 'Salaries, wages, and benefits', '', 1),
    ('Faturalar (Utilities)', 'expense', 'Electricity, water, gas, internet', '', 1),
    ('Ofis Giderleri (Office Supplies)', 'expense', 'Stationery, printer supplies, small equipment', '', 1),
    ('Pazarlama (Marketing)', 'expense', 'Advertising, promotions, campaigns', '', 1),
    ('Seyahat (Travel)', 'expense', 'Business travel, transportation, accommodation', '', 1),
    ('Yemek (Meals)', 'expense', 'Business meals, team lunches, client entertainment', '', 1),
    ('Yazılım (Software)', 'expense', 'Software licenses, subscriptions, SaaS', '', 1),
    ('Profesyonel Hizmetler (Professional Services)', 'expense', 'Legal, accounting, consulting fees', '', 1),
    ('Ekipman (Equipment)', 'expense', 'Hardware, machinery, furniture', '', 1),
    ('Sigorta (Insurance)', 'expense', 'Business insurance, health insurance', '', 1),
    ('Vergiler (Taxes)', 'expense', 'Business taxes, duties', '', 1),
    ('Eğitim (Training)', 'expense', 'Employee training, courses, certifications', '', 1),
    ('Bakım (Maintenance)', 'expense', 'Repairs, maintenance, cleaning services', '', 1),
    ('Diğer Giderler (Other Expenses)', 'expense', 'Miscellaneous expenses', '', 1);

-- income categories
INSERT OR IGNORE INTO categories (name, type, description, icon, is_system) VALUES
    ('Satış Geliri (Sales Revenue)', 'income', 'Revenue from product/service sales', '', 1),
    ('Danışmanlık (Consulting)', 'income', 'Consulting and advisory fees', '', 1),
    ('Diğer Gelir (Other Income)', 'income', 'Interest, refunds, miscellaneous income', '', 1);

-- views
CREATE VIEW IF NOT EXISTS v_monthly_summary AS
SELECT 
    strftime('%Y-%m', transaction_date) AS month,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE 0 END) AS total_income,
    SUM(CASE WHEN type = 'expense' THEN amount_try ELSE 0 END) AS total_expense,
    SUM(CASE WHEN type = 'income' THEN amount_try ELSE -amount_try END) AS net_cashflow
FROM transactions
GROUP BY strftime('%Y-%m', transaction_date)
ORDER BY month;

CREATE VIEW IF NOT EXISTS v_budget_status AS
SELECT 
    c.id AS category_id,
    c.name AS category_name,
    b.month,
    b.amount AS budget,
    COALESCE(SUM(t.amount_try), 0) AS actual,
    b.amount - COALESCE(SUM(t.amount_try), 0) AS remaining,
    CASE 
        WHEN b.amount = 0 THEN 0
        ELSE ROUND(COALESCE(SUM(t.amount_try), 0) * 100.0 / b.amount, 1)
    END AS pct_used
FROM budgets b
INNER JOIN categories c ON c.id = b.category_id
LEFT JOIN transactions t ON t.category_id = b.category_id 
    AND t.type = 'expense'
    AND strftime('%Y-%m', t.transaction_date) = strftime('%Y-%m', b.month)
GROUP BY c.id, c.name, b.month, b.amount;
