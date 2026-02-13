from database import get_connection
import streamlit as st

def search_books(search_type, search_value):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        if search_type == "Book ID":
            query = "SELECT book_id, title, author FROM books WHERE book_id = %s"
            cursor.execute(query, (search_value,))
        elif search_type == "Title":
            query = "SELECT book_id, title, author FROM books WHERE title ILIKE %s"
            cursor.execute(query, (f"%{search_value}%",))
        elif search_type == "Author":
            query = "SELECT book_id, title, author FROM books WHERE author ILIKE %s"
            cursor.execute(query, (f"%{search_value}%",))

        books = cursor.fetchall()
        cursor.close()
        conn.close()

        return books if books else None
    except Exception as e:
        st.error(f"Error searching books: {e}")
        return None

def show_due_dates(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.title, b.author, i.due_date
            FROM books b
            JOIN issued i ON b.book_id = i.book_id
            WHERE i.user_id = %s AND i.returned = FALSE
        """, (user_id,))
        borrowed_books = cursor.fetchall()
        cursor.close()
        conn.close()
        return borrowed_books
    except Exception as e:
        st.error(f"Error during due date fetching: {e}")
        return []

def rank_books_by_popularity():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT b.title, b.author, COUNT(i.book_id) AS borrow_count
            FROM books b
            LEFT JOIN issued i ON b.book_id = i.book_id
            GROUP BY b.book_id
            ORDER BY borrow_count DESC
        """)
        popular_books = cursor.fetchall()
        cursor.close()
        conn.close()
        return popular_books
    except Exception as e:
        st.error(f"Error during ranking books: {e}")
        return []
