import mysql.connector

connect=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    database="student_db"
)

cursor=connect.cursor()

def add_student():
    roll_no=int(input("Enter your Roll No. : "))
    Name=input("Enter Your Name : ")
    Course=input("Enter Your Course : ")
    Semester=input("Enter Your Semester : ")
    Grade=input ("Enter Your Grade : ")

    query="insert into class11 (roll_no,name,course,semester,grade) values (%s,%s,%s,%s,%s)"
    values= (roll_no,Name,Course,Semester,Grade)

    try:
        cursor.execute(query,values)
        connect.commit()
        print("Student added Successfully ")

    except mysql.connector.IntegrityError:
        print("Error : Student already exists ")  

# add_student()

def view_all_student():
    cursor.execute("select * from class11")  
    rows= cursor.fetchall()        
    if rows :
        print("Student records : ")
        for row in rows:
            print(f"Roll No: {row[0]},Name : {row[1]},Course : {row[2]}, Semester : {row[3]},Grade : {row[4]}")

    else :
        print(" No student record found ")

# view_all_student()

def update_student():
    roll_no=int(input("Enter a roll number of the student to update : "))
    cursor.execute("select * from class11 where roll_no = %s",(roll_no,))
    if cursor.fetchone():
        Name=input("Enter new name : ")
        Course=input("Enter new course : ")
        Semester=input("Enter new semester : ")
        Grade=input("Enter new grade : ")

        query = "Update class11 set Name= %s , Course = %s , semester = %s, Grade = %s where roll_no = %s "
        values= (Name , Course, Semester,Grade,roll_no)

        cursor.execute(query,values)
        connect.commit()
        print("Student update successfully")

    else :
        print("Student not found ")   

# update_student()

def delete_student():
    roll_no=int(input("Enter roll num which you want to delete : "))
    cursor.execute("select * from class11 where roll_no = %s ",(roll_no,))
    if cursor.fetchone():
        cursor.execute("delete from class11 where roll_no = %s ",(roll_no,))
        connect.commit()
        print("Student deleted successfully ! ")

    else :
        print("Student not found ")    

# delete_student()

def menu():
    while True :
        print(" Student management system ")
        print("1. Add Student ")
        print("2. View All Student")
        print("3. Update Student ")
        print("4. Delete Student ")
        print("5. Exit ")


        choice = input("Enter Your Choice : ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_student()
        elif choice == '3':
            update_student()   
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print(" Exiting ...")  
            break
        else:
            print("Invalid choice ")  

menu()            

        
         