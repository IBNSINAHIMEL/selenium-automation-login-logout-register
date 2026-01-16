/* ===============================
   DROP OLD DATABASE
   =============================== */
DROP DATABASE IF EXISTS open_book;

/* ===============================
   CREATE DATABASE
   =============================== */
CREATE DATABASE open_book
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE open_book;

/* ===============================
   USERS TABLE
   =============================== */
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    avatar VARCHAR(255) DEFAULT 'default-avatar.png',
    coins INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

/* ===============================
   AUTHORS TABLE
   =============================== */
CREATE TABLE authors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL
);

/* ===============================
   CATEGORY TABLE
   =============================== */
CREATE TABLE category (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

/* ===============================
   BOOKS TABLE
   =============================== */
CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author_id INT NOT NULL,
    category_id INT NOT NULL,
    isbn VARCHAR(50),
    isbn_raw VARCHAR(50),
    description TEXT,
    cover VARCHAR(255),
    file VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_books_author
        FOREIGN KEY (author_id)
        REFERENCES authors(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    CONSTRAINT fk_books_category
        FOREIGN KEY (category_id)
        REFERENCES category(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

/* ===============================
   BOOK REQUESTS TABLE
   =============================== */
CREATE TABLE book_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    book_title VARCHAR(255) NOT NULL,
    request_details TEXT,
    isbn_raw VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_requests_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

/* ===============================
   BOOK REPLIES TABLE
   =============================== */
CREATE TABLE book_replies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL,
    reply_details TEXT,
    file_path VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_replies_request
        FOREIGN KEY (request_id)
        REFERENCES book_requests(id)
        ON DELETE CASCADE
);

/* ===============================
   SAMPLE DATA (OPTIONAL)
   =============================== */
INSERT INTO authors (name) VALUES
('Humayun Ahmed'),
('Rabindranath Tagore');

INSERT INTO category (name) VALUES
('Novel'),
('Poetry');

INSERT INTO books
(title, author_id, category_id, isbn, isbn_raw, description, cover, file)
VALUES
(
 'Nondito Noroke',
 1,
 1,
 '978-984-1234567',
 '9789841234567',
 'A popular Bangla novel by Humayun Ahmed.',
 'admin/uploads/covers/nondito.jpg',
 'admin/uploads/books/nondito.pdf'
);
ALTER TABLE book_requests
ADD COLUMN isbn VARCHAR(50) AFTER book_title;

