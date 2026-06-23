CREATE TABLE IF NOT EXISTS governance_reviews (
    id SERIAL PRIMARY KEY,
    severity VARCHAR(50),
    risk_score INTEGER,
    categories TEXT,
    final_report TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
