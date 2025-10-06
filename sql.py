import sqlite3

## Connect to sqlite
connection=sqlite3.connect("student.db")

##create  a cursor object to insert record,create table, retrieve
cursor=connection.cursor()

## create the table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);

"""

cursor.execute(table_info)

##Insert some more records
cursor.execute('''Insert into STUDENT values('Mridul1','TDM','A',90)''')
cursor.execute('''Insert into STUDENT values('Mridul2','Devops','B',96)''')
cursor.execute('''Insert into STUDENT values('Mridul3','Machine Learning','C',70)''')
cursor.execute('''Insert into STUDENT values('Mridul4','Machine Learning','A',50)''')
cursor.execute('''Insert into STUDENT values('Mridul5','Devops','C',75)''')
cursor.execute('''Insert into STUDENT values('Mridul6','Machine Learning','B',70)''')
cursor.execute('''Insert into STUDENT values('Mridul7','TDM','A',50)''')
cursor.execute('''Insert into STUDENT values('Mridul8','TDM','B',75)''')
cursor.execute('''Insert into STUDENT values('Mridul9','Devops','C',70)''')
cursor.execute('''Insert into STUDENT values('Mridul10','Machine Learning','A',50)''')

#Display all records
print("The inserted records are")
data=cursor.execute('''Select * From STUDENT''')

for row in data:
    print(row)

    #Close the connection
connection.commit()
connection.close()
