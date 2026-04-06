
--run this file directly on db
CREATE DATABASE task_tracker;


CREATE TABLE tasks (
    id        SERIAL PRIMARY KEY,
    title     VARCHAR(100) NOT NULL,
    status    VARCHAR(20)  DEFAULT 'pending',
    created_at TIMESTAMP   DEFAULT NOW()
);