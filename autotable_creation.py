import mysql.connector

# MYSQL connection 
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="manu1999",
    database="banking_db"
)
#create cursor 
mycursor = mydb.cursor()

#create database
try:
    mycursor.execute("""CREATE TABLE IF NOT EXISTS users (
        users_acno int primary key auto_increment,
        users_pass text,
        users_name text,
        users_mob text,
        users_email text,
        users_bal float,
        users_adhar text,
        users_opendate text 
        
        )
        """)

    mycursor.execute("""CREATE TABLE IF NOT EXISTS txn (
        txn_id int primary key auto_increment,
        txn_acno int,
        txn_type text,
        txn_date text,
        txn_amt float,
        txn_updatebal float
        
        )
        """)
    
except mysql.connector.Error as err:
    print("Error:",err)
    
finally:
    if mycursor:
        mycursor.close()
    if mydb:
        mydb.close()