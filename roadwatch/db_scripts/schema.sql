CREATE TABLE Users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(50),
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL, -- Citizen, Officer, Admin, SuperAdmin
    reputation_score INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Complaints (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES Users(id),
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    category VARCHAR(100) NOT NULL,
    severity VARCHAR(50),
    status VARCHAR(50) DEFAULT 'Submitted',
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),
    image_url VARCHAR(255),
    video_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Officers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    department VARCHAR(255),
    assigned_zone VARCHAR(255),
    contact VARCHAR(50)
);

CREATE TABLE Projects (
    id SERIAL PRIMARY KEY,
    project_name VARCHAR(255) NOT NULL,
    road_name VARCHAR(255) NOT NULL,
    contractor VARCHAR(255),
    budget_allocated DECIMAL(15, 2),
    budget_spent DECIMAL(15, 2) DEFAULT 0.00,
    progress_percentage DECIMAL(5, 2) DEFAULT 0.00,
    start_date DATE,
    expected_completion DATE
);

CREATE TABLE RoadHealth (
    id SERIAL PRIMARY KEY,
    road_segment VARCHAR(255) NOT NULL,
    health_score DECIMAL(5, 2),
    risk_score DECIMAL(5, 2),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Notifications (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES Users(id),
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'Unread',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Comments (
    id SERIAL PRIMARY KEY,
    complaint_id INT REFERENCES Complaints(id),
    user_id INT REFERENCES Users(id),
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Votes (
    id SERIAL PRIMARY KEY,
    complaint_id INT REFERENCES Complaints(id),
    user_id INT REFERENCES Users(id),
    vote_type VARCHAR(50) NOT NULL,
    UNIQUE(complaint_id, user_id)
);
