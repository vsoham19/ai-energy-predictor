CREATE DATABASE IF NOT EXISTS survey_db;

USE survey_db;

CREATE TABLE IF NOT EXISTS survey_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    q1 INT,
    q2 INT,
    q3 INT,
    q4 INT,
    q5 INT,
    result VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
