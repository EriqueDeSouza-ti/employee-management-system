CREATE TABLE employees (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    f_name VARCHAR(40) NOT NULL,
    l_name VARCHAR NOT NULL,
    cpf VARCHAR(14) NOT NULL,
    email VARCHAR(80),
    phone varchar(15),
    birth DATE,
    e_role varchar(15)
);

ALTER TABLE employees
ADD CONSTRAINT uk_employees_cpf UNIQUE (cpf);

UPDATE employees
SET e_role = 'standard'
WHERE id = 4;