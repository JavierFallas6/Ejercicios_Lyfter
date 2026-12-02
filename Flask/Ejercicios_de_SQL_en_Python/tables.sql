SET search_path TO lyfter_car_rental;

CREATE TABLE users (
id SERIAL NOT NULL PRIMARY KEY,
name VARCHAR(30) NOT NULL, 
email VARCHAR(45) NOT NULL UNIQUE, 
username VARCHAR(20) UNIQUE, 
password VARCHAR(12) UNIQUE, 
birth_of_date DATE, 
status VARCHAR(20) NOT NULL DEFAULT 'Active' CHECK (status IN ('Active', 'Inactive', 'In debt'))
);

CREATE TABLE cars (
id SERIAL NOT NULL PRIMARY KEY,
brand VARCHAR(15) NOT NULL,
model VARCHAR(15) NOT NULL,
year INTEGER NOT NULL CHECK (year BETWEEN 1950 AND 2050),
status VARCHAR(20) NOT NULL DEFAULT 'Available' CHECK (status IN ('Available', 'Rented'))
);

CREATE TABLE rentals (
id SERIAL NOT NULL PRIMARY KEY,
id_car INTEGER NOT NULL REFERENCES cars(id),
id_user INTEGER NOT NULL REFERENCES users(id),
rental_date DATE NOT NULL DEFAULT CURRENT_DATE,
status VARCHAR(20) NOT NULL DEFAULT 'Active' CHECK (status IN ('Active', 'Returned', 'Completed'))
);