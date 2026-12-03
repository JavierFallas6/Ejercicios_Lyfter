SET search_path TO lyfter_car_rental;

CREATE TABLE rentals (
	id SERIAL NOT NULL PRIMARY KEY,
	id_car INTEGER NOT NULL REFERENCES cars(id),
	id_user INTEGER NOT NULL REFERENCES users(id),
	rental_date DATE NOT NULL DEFAULT CURRENT_DATE,
	status VARCHAR(20) NOT NULL DEFAULT 'Active' CHECK (status IN ('Active', 'Returned', 'Completed'))
);