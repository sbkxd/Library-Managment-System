/* CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    user_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    user_type VARCHAR(50) CHECK (user_type IN ('Student', 'Faculty')),
    number_of_books_borrowed INT DEFAULT 0
);

CREATE TABLE books (
    book_id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    borrowed_by INT REFERENCES users(user_id),
    author VARCHAR(100),
    genres VARCHAR(50),
    publisher VARCHAR(100)
);

CREATE TABLE issued (
    issue_id SERIAL PRIMARY KEY,
    borrow_date DATE NOT NULL,
    due_date DATE NOT NULL,
    returned_date DATE,
    overdue BOOLEAN DEFAULT FALSE,
    book_id INT REFERENCES books(book_id),
    user_id INT REFERENCES users(user_id)
);

CREATE TABLE admin (
    user_id SERIAL PRIMARY KEY,        
    user_name VARCHAR(100) NOT NULL,   
    email VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(15) NOT NULL, 
    password VARCHAR(100) NOT NULL     
);

CREATE TABLE borrow_requests (
    request_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    book_id INT REFERENCES books(book_id),
    status VARCHAR(20) DEFAULT 'Pending',  -- Can be 'Pending', 'Approved', or 'Rejected'
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE users ADD COLUMN password VARCHAR(255);
ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'user';

INSERT INTO users (user_name, phone_number, email, password, role)
VALUES ('Admin', '1234567890', 'admin@example.com', 'admin123', 'admin');

INSERT INTO users (user_name, phone_number, email, password, role)
VALUES ('User', '0987654321', 'user@example.com', 'user123', 'user');



INSERT INTO users (user_name, phone_number, email, password, role, number_of_books_borrowed, user_type)
VALUES 
('Alice Smith', '9876543210', 'alice@example.com', 'password1', 'user', 2, 'Student'),
('Bob Johnson', '9876543211', 'bob@example.com', 'password2', 'user', 0, 'Faculty'),
('Charlie Brown', '9876543212', 'charlie@example.com', 'password3', 'user', 1, 'Student'),
('Diana White', '9876543213', 'diana@example.com', 'password4', 'user', 3, 'Faculty'),
('Eve Black', '9876543214', 'eve@example.com', 'password5', 'admin', 0, 'Faculty'),
('Frank Green', '9876543215', 'frank@example.com', 'password6', 'user', 1, 'Student'),
('Grace Lee', '9876543216', 'grace@example.com', 'password7', 'user', 4, 'Faculty'),
('Hannah Hall', '9876543217', 'hannah@example.com', 'password8', 'user', 0, 'Student'),
('Ivan King', '9876543218', 'ivan@example.com', 'password9', 'user', 2, 'Faculty'),
('John Adams', '9876543219', 'john@example.com', 'password10', 'user', 0, 'Student'),
('Kylie Wright', '9876543220', 'kylie@example.com', 'password11', 'user', 3, 'Student'),
('Leo Walker', '9876543221', 'leo@example.com', 'password12', 'user', 2, 'Faculty'),
('Mia Turner', '9876543222', 'mia@example.com', 'password13', 'user', 1, 'Student'),
('Noah Young', '9876543223', 'noah@example.com', 'password14', 'user', 4, 'Faculty'),
('Olivia Scott', '9876543224', 'olivia@example.com', 'password15', 'user', 0, 'Student'),
('Peter Brown', '9876543225', 'peter@example.com', 'password16', 'user', 2, 'Faculty'),
('Quinn Black', '9876543226', 'quinn@example.com', 'password17', 'user', 1, 'Student'),
('Rachel Green', '9876543227', 'rachel@example.com', 'password18', 'user', 0, 'Faculty'),
('Samuel Lewis', '9876543228', 'samuel@example.com', 'password19', 'user', 3, 'Student'),
('Tina Adams', '9876543229', 'tina@example.com', 'password20', 'user', 1, 'Faculty');



INSERT INTO books (book_name, author, genres, publisher)
VALUES 
('The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', 'Scribner'),
('1984', 'George Orwell', 'Dystopian', 'Secker & Warburg'),
('To Kill a Mockingbird', 'Harper Lee', 'Classic', 'J.B. Lippincott'),
('Pride and Prejudice', 'Jane Austen', 'Romance', 'T. Egerton'),
('The Catcher in the Rye', 'J.D. Salinger', 'Classic', 'Little, Brown'),
('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 'Allen & Unwin'),
('Moby-Dick', 'Herman Melville', 'Adventure', 'Harper & Brothers'),
('War and Peace', 'Leo Tolstoy', 'Historical', 'The Russian Messenger'),
('The Odyssey', 'Homer', 'Epic', 'Ancient Greece'),
('Ulysses', 'James Joyce', 'Modernist', 'Sylvia Beach'),
('Brave New World', 'Aldous Huxley', 'Dystopian', 'Chatto & Windus'),
('Animal Farm', 'George Orwell', 'Satire', 'Secker & Warburg'),
('The Iliad', 'Homer', 'Epic', 'Ancient Greece'),
('The Brothers Karamazov', 'Fyodor Dostoevsky', 'Philosophy', 'The Russian Messenger'),
('Crime and Punishment', 'Fyodor Dostoevsky', 'Psychology', 'The Russian Messenger'),
('The Divine Comedy', 'Dante Alighieri', 'Epic', 'Italy'),
('Harry Potter and the Sorcerer''s Stone', 'J.K. Rowling', 'Fantasy', 'Bloomsbury'),
('The Lord of the Rings', 'J.R.R. Tolkien', 'Fantasy', 'Allen & Unwin'),
('The Chronicles of Narnia', 'C.S. Lewis', 'Fantasy', 'Geoffrey Bles'),
('The Road', 'Cormac McCarthy', 'Post-Apocalyptic', 'Alfred A. Knopf');


CREATE TABLE borrow_requests (
    request_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    book_id INT REFERENCES books(book_id),
    status VARCHAR(20) DEFAULT 'Pending', -- 'Pending', 'Approved', or 'Rejected'
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
*/


