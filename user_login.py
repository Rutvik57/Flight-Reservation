import subprocess
from flight_database import get_connection
class registeration:
    def user_register(self):
        self.__name=input("Enter your Name:")
        self.__email=input("Enter Email Id:")
        self.__mobile=input("Enter Mobile Number:")
        self.__gender=input("Enter Gender[Male|Female]:")
        self.__address=input("Enter Address:")
        self.__password=input("Enter Password:")
        conn=get_connection()
        cur=conn.cursor()
        cur.execute(""" 
                     create table IF NOT EXISTS user_account(id SERIAL PRIMARY KEY,
                     name     varchar(20),
                     email    varchar(20),
                     mobile   varchar(20),
                     gender   char(6),
                     address  varchar(20),
                     password varchar(15)
                     )""")
        cur.execute("insert into user_account (name,email,mobile,gender,address,password)values(%s,%s,%s,%s,%s,%s)",
                    (self.__name,self.__email,self.__mobile,self.__gender,self.__address,self.__password))
        conn.commit()
        cur.close()
        conn.close()
class login:
    def user_login(self):
        email=input("Enter email:")
        password=input("Enter password:")
        conn=get_connection()
        cur=conn.cursor()
        cur.execute("select email,password from user_account where email=%s and password=%s",(email,password))
        rows=cur.fetchall()
        if rows:
            print("Successfully Login")
            subprocess.run(["python","oop33.py","user"])
        else:
            print("invalid email or password")
        cur.close()
        conn.close()
while True:
    print("\n1.If you new user please Registration\n2.Login")
    ch=int(input("Enter your choice:"))
    match ch:
        case 1:
            r1=registeration()
            r1.user_register()
        case 2:
            l1=login()
            l1.user_login()
        