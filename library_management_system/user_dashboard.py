import streamlit as st
from book_management import search_books, show_due_dates, get_connection


def user_dashboard():
    st.title(f"Welcome {st.session_state['user_name']} (User Dashboard)")
    
    if 'user_id' not in st.session_state:
        st.error("You must be logged in to access the dashboard.")
        st.session_state['page'] = 'login'
        st.rerun()


    page = st.sidebar.selectbox("Choose an option", ["Search Books", "View Borrowed Books", "Request to Borrow"])

    if page == "Search Books":
        
        search_type = st.selectbox("Search by", ["Book ID", "Title", "Author"])
        search_value = st.text_input(f"Enter {search_type}")

        if st.button("Search Books", help="search-button"):
            if search_value:
                books = search_books(search_type, search_value)
                if books:
                    st.write("Search Results:")
                    for book in books:
                        st.write(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}")
                else:
                    st.write("No books found.")
            else:
                st.write("Please enter a search value.")
    
    elif page == "View Borrowed Books":
        borrowed_books = show_due_dates(st.session_state['user_id'])
        if borrowed_books:
            st.write("Borrowed Books with Due Dates:")
            for book in borrowed_books:
                st.write(f"Title: {book[0]}, Author: {book[1]}, Due Date: {book[2]}")
        else:
            st.write("No borrowed books found.")

    elif page == "Request to Borrow":
        st.subheader("Request to Borrow a Book")
        book_id = st.number_input("Enter Book ID", min_value=1, step=1)
        due_date = st.date_input("Enter Return Date")
        payment = st.number_input("Enter Payment Amount (if any)", min_value=0.0, step=1.0)

        if st.button("Submit Request", help="submit-request-button"):
            if book_id and due_date and payment >= 0:
                if request_borrow(st.session_state['user_id'], book_id, due_date, payment):
                    st.success("Your borrow request has been sent to the admin for approval.")
            else:
                st.error("Please fill in all fields.")
                
    if st.button("Logout", help="logout-button"):
        st.session_state.clear()
        st.rerun()
        
def request_borrow(user_id, book_id, due_date, payment):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO borrow_requests (user_id, book_id, due_date, payment, status)
            VALUES (%s, %s, %s, %s, %s)
        """, (user_id, book_id, due_date, payment, 'Pending')) 
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error requesting borrow: {e}")
        return False

    
