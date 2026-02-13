import psycopg2
import streamlit as st
from database import get_connection

def excuse_overdue(issue_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE issued
        SET overdue = FALSE
        WHERE issue_id = %s
    """, (issue_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return True

def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return True

def get_overdue_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT issued.issue_id, books.title, users.user_name, issued.due_date 
        FROM issued
        JOIN books ON issued.book_id = books.book_id
        JOIN users ON issued.user_id = users.user_id
        WHERE issued.overdue = TRUE
    """)
    overdue_books = cursor.fetchall()
    cursor.close()
    conn.close()
    return overdue_books
