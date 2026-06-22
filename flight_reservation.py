from flight_database import get_connection 
import sys
class flight_reservation:
    def connection(self):
         self.__conn=get_connection()
         self.__cur=self.__conn.cursor()
    def add_flight(self):
         self.__flight_name=input("Enter Flight Name:")
         self.__source=input("Enter Source Place:")
         self.__destination=input("Enter Destination Place:")
         self.__total_seats=int(input("Enter Total Seat:"))
         self.__available_seats=self.__total_seats
         self.__ticket_price=int(input("Enter Ticket Price:"))
         self.connection()
         self.__cur.execute(""" 
                     create table IF NOT EXISTS flight_details(flight_id SERIAL PRIMARY KEY,
                     flight_name varchar(20),
                     source varchar(20),
                     destination varchar(20),
                     total_seats INT,
                     available_seats INT,
                     ticket_price INT
                     )""")
         
         self.__cur.execute(
            "INSERT INTO flight_details(flight_name,source,destination,total_seats,available_seats,ticket_price) VALUES(%s, %s, %s, %s, %s, %s)",
             (self.__flight_name,self.__source,self.__destination,self.__total_seats,self.__available_seats,self.__ticket_price)
         )
         self.__conn.commit()
         self.__cur.close()
         self.__conn.commit()
    def update_flight(self):
         self.show_all_flights()
         self.connection()
         print("\n1.Flight name\n2.source place\n3.Destination place\n4.Total Seats\n5.Available Seats\n6.Ticket Price")
         ch=int(input("Enter Which data you can update:"))
         id=int(input("Enter Id to update record:"))
         match ch:
              case 1:
                   try:
                         self.__flight_name=input("Enter Flight Name to update:")
                         self.__cur.execute("""Update flight_details set flight_name=%s where flight_id=%s""",(self.__flight_name,id))
                         self.__conn.commit()
                   except Exception as e:
                         print("Error:",e)
              case 2:
                   try:
                         self.__source=input("Enter source to update:")
                         self.__cur.execute("""update set source=%s where id=%s""",(self.__source,id))
                         self.__conn.commit()
                   except Exception as e:
                         print("Error:",e)
              case 3:
                   try:
                         self.__destination=input("Enter destination to update:")
                         self.__cur.execute("""update set destination=%s where id=%s""",(self.__destination,id))
                         self.__conn.commit()
                   except Exception as e:
                         print("Error:",e)
              case 4:
                   try:
                         self.__total_seats=int(input("Enter source to update:"))
                         self.__cur.execute("""update set total_seats=%s where id=%s""",(self.__total_seats,id))
                         self.__conn.commit()
                   except Exception as e:
                         print("Error:",e)
              case 5:
                   try:
                          self.__available_seats=input("Enter Available seats to update:")
                          self.__cur.execute("""update set available_seats=%s where id=%s""",(self.__available_seats,id))
                          self.__conn.commit()
                   except Exception as e:
                          print("Error:",e)
              case 6:
                   try:
                          self.__ticket_price=int(input("Enter Ticket Price to update:"))
                          self.__cur.execute("""update set ticket_price=%s where id=%s""",(self.__ticket_price,id))
                          self.__conn.commit()
                   except Exception as e:
                          print("Error:",e)
         self.__cur.close()
         self.__conn.close()
                   
    def delete_flight(self):
         self.show_all_flights()
         self.connection()
         id=int(input("Enter Id to delete flight:"))
         self.__cur.execute("Delete from flight_details where flight_id=%s",(id))
         self.__conn.commit()
    def search_flight(self):
         self.connection()
         print("\n1.Display all source place flight\n2.Display all Destination Flight\n3.Display flight that between source to destination")
         ch=int(input("Enter your choice:"))
         match ch:
              case 1:
                   search_source=input("Enter Source Place:")
                   try:
                         self.__cur.execute("select * from flight_details where source=%s",(search_source,))
                         row=self.__cur.fetchall()
                   except Exception as e:
                         print("Error:",e)
              case 2:
                   search_destination=input("Enter Destination Place:")
                   try:
                         self.__cur.execute("select * from flight_details where destination=%s",(search_destination,))
                         row=self.__cur.fetchall()
                   except Exception as e:
                         print("Error:",e)
              case 3:
                    search_source=input("Enter Source Place:")
                    search_destination=input("Enter Destination Place:")
                    try:
                              self.__cur.execute("select * from flight_details where source=%s and destination=%s",(search_source,search_destination))
                              row=self.__cur.fetchall()
                    except Exception as e:
                              print("Error:",e)
         for i in row:
              print(i)
         self.__cur.close()
         self.__conn.close()
    def show_all_flights(self):
         self.connection()
         self.__cur.execute(
              "select * from flight_details ORDER BY flight_id"
         )
         rows=self.__cur.fetchall()
         for i in rows:
          print(i)
         self.__cur.close()
         self.__conn.close()
    def get_available_seats(self):
        pass
    def reserve_seat(self):
         self.__source=input("Enter Source Place:")
         self.__destination=input("Enter Destination Place:")
         book_flight=input("Enter Flight Name:")
         self.connection()
         self.__cur.execute("select * from flight_details where flight_name=%s and source=%s and destination=%s",(book_flight,self.__source,self.__destination))
         flights=self.__cur.fetchall()
         for flight in flights:
                print(flight)
         
         book_seat=int(input("Enter how many seat you want to book:"))
         for flight in flights:
                 if book_seat<=flight[5]:
                       try:
                         self.__cur.execute("update flight_details set available_seats=available_seats-%s where flight_id=%s",(book_seat,flight[0]))
                         self.__conn.commit()
                         print("Seat Booked Successfully")
                       except Exception as e:
                         print("Error:",e)
                 else:
                       print("Not enough seats available")
    def cancel_reservation(self):
         pass
    def display_booking_history(self):
         pass
f1=flight_reservation()

while True:
     role=sys.argv[1]
     if role=="admin":
          print("\n1.Add Flight\n2.Show All Flight\n3.Update Flight\n4.Search Flight\n5.Delete Flight")
          ch=int(input("Enter your choice:"))
          match ch:
               case 1:
                    f1.add_flight()
               case 2:
                    f1.show_all_flights()
               case 3:
                    f1.update_flight()
               case 4:
                    f1.search_flight()
               case 5:
                    f1.delete_flight()
               case 0:
                    exit()
     elif role=="user":
           print("\n1.Show All Flight\n2.Search Flight\n3.book flight\n4.booking history\n5.Cancel Booking\n6.Available Seats")
           ch=int(input("Enter your choice:"))
           match ch:
                case 1:
                     f1.show_all_flights()
                case 2:
                     f1.search_flight()
                case 3:
                     f1.reserve_seat()
                case 4:
                     f1.booking_history()
                case 5:
                     f1.cancel_reservation()
                case 6:
                     f1.get_available_seats()   
                case 0:
                     exit()