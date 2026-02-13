import streamlit as st
from datetime import date
from book_management import show_due_dates, rank_books_by_popularity, search_books
from auth import register_user, register_admin
from overdue_management import excuse_overdue, delete_book, get_overdue_books
from database import get_connection

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("css.css")

def admin_dashboard():
    if 'user_id' not in st.session_state or st.session_state.get('role') != 'Admin':
        st.error("You must be logged in as an admin to access this page.")
        st.session_state['page'] = 'login'
        st.rerun()

    st.title(f"Welcome Admin {st.session_state['user_name']} (Admin Dashboard)")

    page = st.sidebar.selectbox(
        "Choose an option",
        [
            "Manage Borrow Requests",
            "Overdue Books",
            "Search Books",
            "Sort Books by Popularity",
            "Add a Book",
            "Add a User",
            "Issue a Book",
            "Delete a Book"
        ]
    )
 
    if page == "Manage Borrow Requests":
        st.subheader("Pending Borrow Requests")
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT r.request_id, b.title, u.user_name, r.due_date, r.payment, r.book_id, r.user_id
                FROM borrow_requests r
                JOIN books b ON r.book_id = b.book_id
                JOIN users u ON r.user_id = u.user_id
                WHERE r.status = 'Pending'
            """)
            requests = cursor.fetchall()
            cursor.close()
            conn.close()

            if requests:
                for request in requests:
                    st.write(f"""
                        **Request ID:** {request[0]}
                        **Book Name:** {request[1]}
                        **Requested By:** {request[2]}
                        **Requested Retrun Date:** {request[3]}
                        **Payment Amount:** ₹{request[4]:.2f}
                    """)
                    if st.button(f"Approve Request {request[0]}", key=f"approve_{request[0]}", help="approve-button"):
                        if approve_borrow_request(request[0], request[6], request[5]):
                            st.success(f"Request for '{request[1]}' approved!")
                            st.rerun()

                    if st.button(f"Reject Request {request[0]}", key=f"reject_{request[0]}", help="reject-button"):
                        if reject_borrow_request(request[0]):
                            st.success(f"Request for '{request[1]}' rejected!")
                            st.rerun()
            else:
                st.write("No pending borrow requests.")
        except Exception as e:
            st.error(f"Error fetching borrow requests: {e}")
    elif page == "Overdue Books":
        st.subheader("Manage Overdue Books")

        overdue_books = get_overdue_books()
        if overdue_books:
            for book in overdue_books:
                st.write(f"**Issue ID:** {book[0]}, **Book Name:** {book[1]}, **Borrowed By:** {book[2]}, **Due Date:** {book[3]}")

                if st.button(f"Excuse Overdue {book[0]}", key=f"excuse_{book[0]}"):
                    if excuse_overdue(book[0]):
                        st.success(f"Overdue for '{book[1]}' excused!")
                        st.rerun()
        else:
            st.info("No overdue books found.")


    elif page == "Search Books":
        st.subheader("Search Books")
        search_type = st.selectbox("Search by", ["Book ID", "Title", "Author"])
        search_value = st.text_input(f"Enter {search_type}")

        if st.button("Search Books"):
            if search_value:
                books = search_books(search_type, search_value)
                if books:
                    st.write("Search Results:")
                    for book in books:
                        st.write(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}")
                else:
                    st.info("No books found.")
            else:
                st.error("Please enter a search value.")

    elif page == "Sort Books by Popularity":
        st.subheader("Books Ranked by Popularity")

        popular_books = rank_books_by_popularity()
        if popular_books:
            for book in popular_books:
                st.write(f"**Title:** {book[0]}, **Author:** {book[1]}, **Times Borrowed:** {book[2]}")
        else:
            st.info("No data available.")


    elif page == "Add a Book":
        st.subheader("Add a New Book")
        book_name = st.text_input("Book Name")
        author = st.text_input("Author")
        genre = st.text_input("Genre")
        publisher = st.text_input("Publisher")

        if st.button("Add Book"):
            if book_name and author and genre and publisher:
                try:
                    conn = get_connection()
                    cursor = conn.cursor()
                    cursor.execute("""
                        INSERT INTO books (title, author, genres, publisher)
                        VALUES (%s, %s, %s, %s)
                    """, (book_name, author, genre, publisher))
                    conn.commit()
                    cursor.close()
                    conn.close()
                    st.success("Book added successfully.")
                except Exception as e:
                    st.error(f"Error adding book: {e}")
            else:
                st.error("Please fill in all fields.")


    elif page == "Add a User":
        st.subheader("Add a New User")
        user_name = st.text_input("User Name")
        email = st.text_input("Email")
        phone_number = st.text_input("Phone Number")
        password = st.text_input("Password", type="password")

        if st.button("Add User"):
            if user_name and email and phone_number and password:
                try:
                    conn = get_connection()
                    cursor = conn.cursor()
                    cursor.execute("""
                        INSERT INTO users (user_name, email, phone_number, password, role, number_of_books_borrowed, user_type)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """, (user_name, email, phone_number, password, "User", 0, "Student"))
                    conn.commit()
                    cursor.close()
                    conn.close()
                    st.success("User added successfully.")
                except Exception as e:
                    st.error(f"Error adding user: {e}")
            else:
                st.error("Please fill in all fields.")


    elif page == "Issue a Book":
        st.subheader("Issue a Book to a User")
        user_id = st.number_input("Enter User ID", min_value=1, step=1)
        book_id = st.number_input("Enter Book ID", min_value=1, step=1)
        borrow_date = st.date_input("Enter Borrow Date", value=date.today())
        due_date = st.date_input("Enter Due Date")

        if st.button("Issue Book"):
            if user_id and book_id and borrow_date and due_date:
                try:
                    conn = get_connection()
                    cursor = conn.cursor()
                    cursor.execute("""
                        INSERT INTO issued (borrow_date, due_date, book_id, user_id)
                        VALUES (%s, %s, %s, %s)
                    """, (borrow_date, due_date, book_id, user_id))
                    conn.commit()
                    cursor.close()
                    conn.close()
                    st.success("Book issued successfully.")
                except Exception as e:
                    st.error(f"Error issuing book: {e}")
            else:
                st.error("Please fill in all fields.")

    elif page == "Delete a Book":
        st.subheader("Delete a Book")
        book_id = st.number_input("Enter Book ID", min_value=1, step=1)

        if st.button("Delete Book"):
            if book_id:
                if delete_book(book_id):
                    st.success(f"Book with ID {book_id} deleted successfully.")
                    st.rerun()
            else:
                st.error("Please enter a valid Book ID.")

    if st.button("Logout", help="logout-button"):
        st.session_state.clear()
        st.rerun()


def approve_borrow_request(request_id, user_id, book_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE borrow_requests
            SET status = 'Approved'
            WHERE request_id = %s
        """, (request_id,))

        cursor.execute("""
            INSERT INTO issued (borrow_date, due_date, book_id, user_id)
            VALUES (CURRENT_DATE, CURRENT_DATE + INTERVAL '14 days', %s, %s)
        """, (book_id, user_id))
        cursor.execute("""
            UPDATE users
            SET number_of_books_borrowed = number_of_books_borrowed + 1
            WHERE user_id = %s
        """, (user_id,))

        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error approving borrow request: {e}")
        return False


def reject_borrow_request(request_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE borrow_requests
            SET status = 'Rejected'
            WHERE request_id = %s
        """, (request_id,))

        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error rejecting borrow request: {e}")
        return False