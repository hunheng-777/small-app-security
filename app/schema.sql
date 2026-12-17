
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'user',
    status TEXT NOT NULL DEFAULT 'ACTIVE'
);

INSERT OR IGNORE INTO users (username, email, role, status)
VALUES
    ('admin', 'admin@example.com', 'admin', 'ACTIVE'),
    ('tola', 'tola@example.com', 'user', 'ACTIVE'),
    ('dara', 'dara@example.com', 'user', 'INACTIVE');
