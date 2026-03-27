import sqlite3

db_path = "C:/Users/T-Gamer/Projetos_IA/mcp-sqlite-manager/my_portfolio_data.db"
conn = sqlite3.connect(db_path)
conn.execute("""
CREATE TABLE IF NOT EXISTS salary_benchmarks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_title TEXT,
    company TEXT,
    location TEXT,
    salary_raw TEXT,
    salary_value REAL,
    currency TEXT,
    source TEXT,
    scraped_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.execute("""
INSERT INTO salary_benchmarks (job_title, company, location, salary_raw, salary_value, currency, source) VALUES 
('Data Engineer', 'TechCorp', 'New York', '$140,000', 140000.0, 'USD', 'builtin.com'),
('Data Engineer', 'DataInc', 'San Francisco', '$160,000', 160000.0, 'USD', 'builtin.com'),
('Data Engineer', 'AI Start', 'Remote', '$135,000', 135000.0, 'USD', 'builtin.com'),
('Data Engineer', 'FinServe', 'Chicago', '$125,000', 125000.0, 'USD', 'builtin.com'),
('Data Engineer', 'HealthTech', 'Boston', '$145,000', 145000.0, 'USD', 'builtin.com');
""")
conn.commit()
conn.close()
