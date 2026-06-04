import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Jagat@123"
#    database="studentdb"
)

if conn.is_connected():
    print("connection established")
print(conn)
print(conn.is_connected)

mycursor = conn.cursor()
mycursor.execute('show databases')


for x in mycursor:
 print(x)

# mycursor = conn.cursor()
# mycursor.execute('create database pythondb')
# print(mycursor)

#create a table

mycursor = conn.cursor()
mycursor.execute('use pythondb')
mycursor.execute('create table student(name varchar(50), branch varchar(10), id int)')
mycursor.execute('show tables')

for x in mycursor:
   print(x)

sql='insert into student (name,branch,id) values(%s,%s,%s)' 
#val ={'john','csc', 56}
val = [('john','csc', '56'),('Mike','IT', '78'), ('Tyson','ME', '80')]
mycursor.executemany(sql,val)
conn.commit()
print(mycursor.rowcount,"record inserted")