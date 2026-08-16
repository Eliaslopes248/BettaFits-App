-- CREATE USERS TABLE
CREATE TABLE users (
    user_id CHAR(36) PRIMARY KEY,

    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE NOT NULL,

    username VARCHAR(30) NOT NULL,
    password_hash VARCHAR(60) NOT NULL,

    user_email VARCHAR(150) NOT NULL,
    joined_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,


    CONSTRAINT unique_username UNIQUE (username),
    CONSTRAINT unique_user_email UNIQUE (user_email)
);