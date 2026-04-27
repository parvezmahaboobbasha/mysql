import mysql.connector
db1=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Parvez@2004",
    database="mydatabase"
)
# mycursor = db1.cursor()

# # mycursor.execute("CREATE TABLE customers (name VARCHAR(255), address VARCHAR(255))")
# # mycursor.execute("desc customers")
# # for x in mycursor:
# #     print(x)

# sql="insert into customers (name,address) values(%s,%s)"
# val=('john',"highway 21")
# mycursor.execute(sql,val)
# # print(mycursor.rowcount,"record inserted.")
# mycursor.execute("select * from customers")
# for x in mycursor:
#     print(x)


# mycursor = db1.cursor()
# sql="insert into customers(name,address) Values(%s,%s)"
# # sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"

# val=[
#     ('Peter', 'Lowstreet 4'),
#   ('Amy', 'Apple st 652'),
#   ('Hannah', 'Mountain 21'),
#   ('Michael', 'Valley 345'),
#   ('Sandy', 'Ocean blvd 2'),
#   ('Betty', 'Green Grass 1'),
#   ('Richard', 'Sky st 331'),
#   ('Susan', 'One way 98'),
#   ('Vicky', 'Yellow Garden 2'),
#   ('Ben', 'Park Lane 38'),
#   ('William', 'Central st 954'),
#   ('Chuck', 'Main Road 989'),
#   ('Viola', 'Sideway 1633')
# ]

# mycursor.executemany(sql, val)

# db1.commit()
# print(mycursor.rowcount,"was inserted.")



# mycursor=db1.cursor()
# mycursor.execute('Select * from customers')
# # myresult=mycursor.fetchall()
# myresult = mycursor.fetchone()

# for x in mycursor:
#     print(x)

# mycursor = db1.cursor()

# sql = "SELECT * FROM customers WHERE address ='Park Lane 38'"

# mycursor.execute(sql)

# myresult = mycursor.fetchall()

# for x in myresult:
#   print(x)

mycursor=db1.cursor()
sql="select * from customers where address=%s"
adr=('yellow garden 2',)
mycursor=db1.cursor()
myresult = mycursor.fetchall()

for x in myresult:
  print(x)

