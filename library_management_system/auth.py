import psycopg2
import streamlit as st
from database import get_connection



def register_user(name, email, phone_number, password, user_type, user_role):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO users (user_name, email, phone_number, password, role, number_of_books_borrowed, user_type)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, email, phone_number, password, user_role, 0, user_type))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error during registration: {e}")
        return False


def register_admin(name, email, phone_number, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO admin (user_name, email, phone_number, password)
            VALUES (%s, %s, %s, %s)
        """, (name, email, phone_number, password))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        st.error(f"Error during admin registration: {e}")
        return False

def validate_login(email, password, role):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        if role == "Admin":
            cursor.execute("""
                SELECT user_id, user_name, 'Admin' AS role FROM admin
                WHERE email = %s AND password = %s
            """, (email, password))
        else:
            cursor.execute("""
                SELECT user_id, user_name, role FROM users
                WHERE email = %s AND password = %s
            """, (email, password))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        return user
    except Exception as e:
        st.error(f"Error during login validation: {e}")
        return None

def update_user_details(user_id, phone_number=None, email=None):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        update_fields = []
        params = []
        
        if phone_number:
            update_fields.append("phone_number = %s")
            params.append(phone_number)
        
        if email:
            update_fields.append("email = %s")
            params.append(email)
        
        if not update_fields:
            st.warning("No update fields provided")
            return False
        
        params.append(user_id)
        
        query = f"""
            UPDATE users
            SET {', '.join(update_fields)}
            WHERE user_id = %s
        """
        
        cursor.execute(query, tuple(params))
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return True
    except Exception as e:
        st.error(f"Error updating user details: {e}")
        return False

def get_user_borrowing_limits(user_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                user_type, 
                number_of_books_borrowed,
                CASE 
                    WHEN user_type = 'Faculty' THEN 5
                    WHEN user_type = 'Student' THEN 3
                    ELSE 0
                END AS max_books_allowed
            FROM users
            WHERE user_id = %s
        """, (user_id,))
        
        user_details = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        return user_details
    except Exception as e:
        st.error(f"Error fetching user borrowing limits: {e}")
        return None