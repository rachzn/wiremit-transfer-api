PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS recipients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    account_number TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE IF NOT EXISTS transfers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    recipient_id INTEGER NOT NULL,
    amount REAL NOT NULL CHECK(amount BETWEEN 10 AND 1000),
    fee REAL NOT NULL,
    total REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING'
        CHECK(status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')),
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (customer_id) REFERENCES customers(id),
    FOREIGN KEY (recipient_id) REFERENCES recipients(id)
);

-- SAMPLE CUSTOMERS

INSERT INTO customers (name, email) VALUES
('Rachel A', 'rachel@example.com'),
('Rebekah B', 'rebekah@example.com'),
('Sarah C', 'sarah@example.com'),
('Esther D', 'esther@example.com'),
('Ruth E', 'ruth@example.com');

-- SAMPLE RECIPIENTS

INSERT INTO recipients (customer_id, name, account_number) VALUES
(1, 'Deborah', 'ACC001'),
(1, 'Hannah', 'ACC002'),
(2, 'Mary', 'ACC003'),
(2, 'Elizabeth', 'ACC004'),
(3, 'Naomi', 'ACC005'),
(3, 'Miriam', 'ACC006'),
(4, 'Abigail', 'ACC007'),
(5, 'Lydia', 'ACC008');

-- SAMPLE TRANSFERS

INSERT INTO transfers
(customer_id, recipient_id, amount, fee, total, status, created_at)
VALUES
(1, 1, 100, 3, 103, 'PENDING', datetime('now', '-2 hours')),
(1, 2, 50, 2, 52, 'PAID', datetime('now', '-1 day')),
(2, 3, 200, 6, 206, 'PENDING', datetime('now', '-3 hours')),
(2, 4, 10, 2, 12, 'FAILED', datetime('now', '-2 days')),
(3, 5, 500, 15, 515, 'PAID', datetime('now', '-5 days')),
(3, 6, 75, 2.25, 77.25, 'CANCELLED', datetime('now', '-4 days')),
(4, 7, 1000, 30, 1030, 'PENDING', datetime('now', '-30 minutes')),
(5, 8, 25, 2, 27, 'PAID', datetime('now', '-10 days')),
(1, 1, 300, 9, 309, 'FAILED', datetime('now', '-15 days')),
(2, 3, 150, 4.5, 154.5, 'PAID', datetime('now', '-20 days'));