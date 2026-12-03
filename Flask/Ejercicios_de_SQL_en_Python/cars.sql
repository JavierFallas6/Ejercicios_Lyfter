SET search_path TO lyfter_car_rental;

CREATE TABLE cars (
    id SERIAL NOT NULL PRIMARY KEY,
    brand VARCHAR(15) NOT NULL,
    model VARCHAR(15) NOT NULL,
    year INTEGER NOT NULL,
	status VARCHAR(20) NOT NULL DEFAULT 'Available' CHECK (status IN ('Available', 'Rented','Unavailable'))
);

INSERT INTO cars (brand, model, year)
VALUES
('Toyota', 'Corolla', 2020),
('Honda', 'Civic', 2021),
('Hyundai', 'Accent', 2019),
('Nissan', 'Sentra', 2022),
('Kia', 'Sportage', 2023),
('Toyota', 'Yaris', 2018),
('Ford', 'Focus', 2020),
('Chevrolet', 'Cruze', 2019),
('Mazda', 'CX5', 2022),
('Suzuki', 'Swift', 2021),
('Toyota', 'RAV4', 2023),
('Honda', 'CRV', 2020),
('Nissan', 'Versa', 2018),
('Hyundai', 'Tucson', 2022),
('Kia', 'Rio', 2019),
('BMW', '320i', 2021),
('Mercedes', 'C200', 2022),
('Audi', 'A4', 2020),
('Volkswagen', 'Jetta', 2021),
('Subaru', 'Forester', 2023);