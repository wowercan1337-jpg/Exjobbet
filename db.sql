-- Skapa databasen om den inte finns
CREATE DATABASE IF NOT EXISTS tractor_system;
USE tractor_system;

-- Skapa tabellen machines med nya kolumner för simulation
CREATE TABLE IF NOT EXISTS machines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    speed_kmh FLOAT,
    battery_pct FLOAT,
    volt INT,
    ampere FLOAT,
    weight_kg FLOAT,
    dragforce_n FLOAT,
    tipload_kg FLOAT,
    tire_width_mm INT,
    tire_pressure FLOAT DEFAULT 2.5,    -- nytt: tryck i bar
    motor_force FLOAT DEFAULT 500,      -- nytt: motorens max kraft i N
    max_accel FLOAT DEFAULT 2           -- nytt: max acceleration i m/s²
);

-- Skapa tabellen för laddstationer (samma som tidigare)
CREATE TABLE IF NOT EXISTS charging_stations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    region VARCHAR(100),
    price_kwh FLOAT,
    max_kw INT
);

-- Lägg in maskiner med nya kolumner
INSERT INTO machines (name,speed_kmh,battery_pct,volt,ampere,weight_kg,dragforce_n,tipload_kg,tire_width_mm,motor_force,max_accel,tire_pressure)
VALUES
('H130E',10,100,12,40,500,400,400,241,400,2,2.5),
('Heracles H220E',12,100,24,55,2600,1500,1500,254,1500,1.8,2.6),
('Heracles H280E',15,100,48,60,3000,1800,1500,254,1800,1.6,2.7);

-- Lägg in laddstationer
INSERT INTO charging_stations (name,region,price_kwh,max_kw)
VALUES
('Luleå Energi','Norrland',2.1,120),
('Stockholm SuperCharge','Svealand',2.8,200),
('Malmö PowerHub','Skåne',2.9,200);