CREATE TABLE users (
    id INT PRIMARY KEY,
    email TEXT UNIQUE,
    name TEXT
);

INSERT INTO users VALUES (1, 'a@mail.com', 'Alice');
INSERT INTO users VALUES (2, 'b@mail.com', 'Bob');

SELECT * FROM users;
SELECT * FROM users WHERE id = 1;

UPDATE users SET name = 'Alicia' WHERE id = 1;
DELETE FROM users WHERE id = 2;
