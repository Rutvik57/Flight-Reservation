import subprocess
from flight_database import get_connection
def admin_login():
    email=input("Enter email:")
    password=input("Enter password:")
    conn=get_connection()
    cur=conn.cursor()
    try:
        cur.execute("select email,password from admin_account where email=%s and password=%s",(email,password))
        rows=cur.fetchall()
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        cur.close()
        conn.close()
    if rows:
        print("Successfully Login")
        is_admin=True
        while is_admin:
             print("1.Show all user\n2.Update Users\n3.Delete Users\n4.flight Edit")
             ch=int(input("Enter your choice: "))
             match ch:
                 case 1:
                     conn=get_connection()
                     cur=conn.cursor()
                     cur.execute("select * from user_account")
                     users=cur.fetchall()
                     for user in users:
                         print(user)
                         cur.close()
                         conn.close()
                 case 2:
                     conn=get_connection()
                     cur=conn.cursor()
                     email_to_update=input("Enter the email of the user to update:")
                     new_name=input("Enter new name:")
                     new_mobile=input("Enter new mobile number:")
                     new_gender=input("Enter new gender:")
                     new_address=input("Enter new address:") 
                     new_password=input("Enter new password:")
                     try:
                         cur.execute("update user_account set name=%s, mobile=%s, gender=%s, address=%s, password=%s where email=%s", (new_name, new_mobile, new_gender, new_address, new_password, email_to_update))
                         conn.commit()
                         print("User updated successfully")
                     except Exception as e:
                         print(f"Error occurred: {e}")
                     finally:
                         cur.close()
                         conn.close()
                 case 3:
                     conn=get_connection()
                     cur=conn.cursor()
                     email_to_delete=input("Enter the email of the user to delete:")
                     id=input("Enter the id of the user to delete:")
                     try:
                         cur.execute("delete from user_account where email=%s and id=%s", (email_to_delete, id))
                         conn.commit()
                         print("User deleted successfully")
                     except Exception as e:
                         print(f"Error occurred: {e}")
                     finally:
                         cur.close()
                         conn.close()
                 case 4:
                     subprocess.run(["python","oop33.py","admin"])
                 case 0:
                     is_admin=False
    else:
        print("Invalid Email or Password")
admin_login()
