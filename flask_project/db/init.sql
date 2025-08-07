-- Create database if not exists (optional but good practice)
CREATE DATABASE IF NOT EXISTS auth_db;
USE auth_db;

-- Create user with proper permissions (THIS WAS MISSING)
CREATE USER IF NOT EXISTS 'flaskuser'@'%' IDENTIFIED BY 'flaskpass';
GRANT ALL PRIVILEGES ON auth_db.* TO 'flaskuser'@'%';
FLUSH PRIVILEGES;

-- Your existing table definitions
CREATE TABLE IF NOT EXISTS users (
    uid INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(128) NOT NULL,
    email VARCHAR(100) UNIQUE,
    role VARCHAR(20) DEFAULT 'user',
    description TEXT
);

CREATE TABLE IF NOT EXISTS people (
    pid INT AUTO_INCREMENT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT,
    job TEXT
);
