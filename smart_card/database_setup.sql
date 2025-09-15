-- Create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS entry_system_db;
USE entry_system_db;

-- Create the users table to store registered card holders
CREATE TABLE IF NOT EXISTS users (
    card_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL
);

-- Create the access_logs table to record entry events
CREATE TABLE IF NOT EXISTS access_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    card_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (card_id) REFERENCES users(card_id)
);

-- Insert a sample user record for testing
INSERT IGNORE INTO users (card_id, name, phone) VALUES
('04A224B36C', 'John Doe', '+911234567890');
