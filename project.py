import csv
import os
import numpy as np
import matplotlib.pyplot as plt

# -------------------GLOBAL DATA DEFINITIONS---------------------
# Define headers for the CSV files
schoolbase_header = ['admissionno', 'name', 'fathername', 'mothername', 'address', 'yearofadmin', 'singlechild']
phonedirectory_students_header = ['admissionno', 'father', 'mother']
adminbase_header = ['employno', 'name', 'subject', 'salary', 'address', 'yearofjoin', 'clteacher', 'section']
phonedirectory_employees_header = ['employno', 'empphone']

# Sample data for students
schoolbase_data = [
    [24, 'RAMYA SEHGAL', 'VIKAS SEHGAL', 'SHILPI SEHGAL', '133-MAHAGUN MODERN,MILANO,GREATER NOIDA', 2004, 'NO'],
    [196, 'AARIV KHURRANA', 'LATIK KHURRANA', 'KHUWAISH KHURRANA', 'SUPREME ENGLAVE,MAYUR VIHAR,DELHI91', 2014, 'YES'],
    [166, 'AARYAN DOGRA', 'VAIBHAV DOGRA', 'VINITA DOGRA', 'FINE HOME APTS,MAYUR VIHAR,DELHI91', 2010, 'NO'],
    [770, 'PRATHAM AGGARWAL', 'ABHINAV AGGARWAL', 'NANDINI AGGARWAL', 'ANKUR APTS,PATPAR GANJ,DELHI', 2011, 'YES'],
    [666, 'PARIKSHIT MATHUR', 'VISHAL MATHUR', 'SHALINI MATHUR', 'SAHYOG APTS,MAYUR VIHAR,DELHI91', 2011, 'YES'],
    [321, 'SAHIL MATHUR', 'SHIVAANG MATHUR', 'MEHA MATHUR', 'SAHYOG APTS,MAYUR VIHAR,DELHI91', 2006, 'YES'],
    [998, 'SAMRISHI SINGH', 'MUKUL SINGH', 'MOLLIKA SINGH', 'HINDUSTAN TIMES APTS,DELHI91', 2013, 'NO'],
    [109, 'NEERJAH SHARMA', 'VINOD SHARMA', 'YOGITA SHARMA', '233D,ATS APTS,GREATER NOIDA', 2014, 'NO'],
    [222, 'GURMEET KAUR', 'TARANJEET KAUR', 'HARPREET KAUR', 'AMPRAPALLI,GHAZIABAD,KAUSHAMBI', 2010, 'YES'],
    [749, 'RITU KUMAR', 'RAJENDRA KUMAR', 'NAYANI KUMAR', 'POCKET-4,DDA FLT21,DELHI91', 2008, 'NO'],
    [665, 'ARUSHI SHARMA', 'CRAIG SHARMA', 'PREETI SHARMA', 'ANAND LOK PURVASHA,FLAT 34A', 2010, 'YES'],
    [782, 'SNIGDHA MATHUR', 'NITIN MATHUR', 'NAINA MATHUR', '161-AMARJYOTI APTS MV-1,DELHI91', 2006, 'NO'],
    [812, 'RITVIKA SINGH', 'HIMANSHU SINGH', 'MEGHA SINGH', 'EKTA GARDENS,MAYUR VIHAR,DELHI', 2015, 'YES'],
    [649, 'ARYAN GUPTA', 'KUNAL GUPTA', 'AARYKA GUPTA', 'MAHAGUN MODERN,ROMANO,GREATER NOIDA', 2017, 'NO'],
    [633, 'SUNIL GUPTA', 'RAHUL GUPTA', 'NIDHI GUPTA', 'AMRAPALI ZODIAC,FLAT-23 A,NOIDA', 2019, 'YES'],
    [310, 'HARSH SINGH', 'NAVNEET SINGH', 'HARSHITA SINGH', '121-DELHI POLICE FLAT,DELHI91', 2018, 'YES']
]

phonedirectory_students_data = [
    [24, 9819099990, 9819904561], [196, 9814444777, 9822015689], [166, 9819099945, 8891236679],
    [770, 9823556678, 9819978445], [666, 8824260545, 9819966712], [321, 8825467789, 9819000123],
    [998, 9786441231, 9819904123], [109, 9819066612, 9819900569], [222, 9800665512, 9819904567],
    [749, 8819799990, 9810000002], [665, 8822099990, 9819999922], [782, 4498099990, 9819977777],
    [812, 9699099990, 9819955566], [649, 9866099990, 9819900011], [633, 9661099990, 9819222111],
    [310, 9771099990, 9819944556]
]

# Sample data for employees
adminbase_data = [
    [9024, 'MOHITA PORAWAL', 'POL. SCIENCE', 1590000, '93-MAHAGUN MODERN,MILANO,GREATER NOIDA', 2014, 'YES', 'RADHAKRISHNA'],
    [5196, 'AARHAN MALLIK', 'THEATRE', 1200000, 'VASUNDHRA ENGLAVE,MAYUR VIHAR,DELHI91', 2011, 'NO', '-'],
    [6366, 'SAURABH DAS', 'BST', 1700000, 'BHAGYAVAN APTS,MAYUR VIHAR,DELHI91', 2009, 'YES', 'SMITH'],
    [7703, 'SHIVANI CHATURVEDI', 'CHEMISTRY', 1470000, 'ANKUR APTS,PATPAR GANJ,DELHI', 2010, 'YES', 'KALAM'],
    [6602, 'ALKA SRIVASTAVA', 'MATHEMATICS', 1450000, 'SAHYOG APTS,MAYUR VIHAR,DELHI91', 2013, 'YES', 'RAMAN'],
    [3986, 'DEEPIKA KAKKAR', 'COMPUTER SCIENCE', 2400000, 'SAHYOG APTS,MAYUR VIHAR,DELHI91', 2006, 'NO', '-'],
    [9409, 'BEENA RATH SINGH', 'ECONOMICS', 2000000, 'HINDUSTAN TIMES APTS,DELHI91', 2018, 'YES', 'YUNUS'],
    [8926, 'NILESH SHARMA', 'BST', 3412000, '233D,ATS APTS,GREATER NOIDA', 2015, 'NO', '-'],
    [2201, 'SHEFALI KAUR', 'HISTORY', 1200000, 'AMPRAPALLI,GHAZIABAD,KAUSHAMBI', 2015, 'YES', 'AMBEDKAR']
]

phonedirectory_employees_data = [
    [9024, 9819099690], [5196, 9814004777], [6366, 9819189945], [7703, 9823546678],
    [6602, 8124260545], [3986, 8825067789], [9409, 9786441251], [8926, 9819386612],
    [2201, 9800765512]
]

#-------------------Function to initialize CSV files with sample data---------------
def initialize_csv_files():
    # Write student data to schoolbase.csv
    with open("schoolbase.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(schoolbase_header)
        writer.writerows(schoolbase_data)

    # Write student phone data to phonedirectory_students.csv
    with open("phonedirectory_students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(phonedirectory_students_header)
        writer.writerows(phonedirectory_students_data)

    # Write employee data to adminbase.csv
    with open("adminbase.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(adminbase_header)
        writer.writerows(adminbase_data)

    # Write employee phone data to phonedirectory_employees.csv
    with open("phonedirectory_employees.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(phonedirectory_employees_header)
        writer.writerows(phonedirectory_employees_data)

#----------------CHECKING/ERROR CORRECTION FOR STRING/ALPHABETS---------------
def checkalpha(x):
    while not all(c.isalpha() or c.isspace() for c in x):
        print("Please enter a valid value (only alphabets and spaces).")
        x = input("New value: ")
    return x

#-------------------STUDENT DATABASE ADD DATA BY USER---------------------
def adddata():
    records = int(input("How many records do you want to enter? "))
    new_student_data = []
    new_phone_data = []
    for _ in range(records):
        admisn = int(input("ADMISSION NUMBER: "))
        student = input("NAME OF STUDENT: ")
        student = checkalpha(student)
        f_name = input("FATHER'S NAME: ")
        f_name = checkalpha(f_name)
        m_name = input("MOTHER'S NAME: ")
        m_name = checkalpha(m_name)
        address = input("HOME ADDRESS: ")
        year = int(input("YEAR OF ADMISSION: "))
        sibling = input("ANY SIBLING IN SCHOOL (YES/NO): ").upper()
        f_phone = int(input("FATHER'S PHONE NUMBER: "))
        m_phone = int(input("MOTHER'S PHONE NUMBER: "))
        
        new_student_data.append([admisn, student, f_name, m_name, address, year, sibling])
        new_phone_data.append([admisn, f_phone, m_phone])

    with open("schoolbase.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(new_student_data)
        
    with open("phonedirectory_students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(new_phone_data)
        
    print(records, "records were added successfully.")
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu1()

#-------------------------STUDENT DATABASE UPDATE DATA BY USER------------------
def updatedata():
    print("What do you want to update in student database? See the options listed below ")
    print("1. Name\n2. Father's name\n3. Mother's name\n4. Address\n5. Sibling details\n6. Year of admission\n7. Father's phone number\n8. Mother's phone number")
    
    number = int(input("Enter admission number: "))
    edit = input("Enter the respective number of information you wanted to update: ")
    
    if edit in ["1", "2", "3", "4", "5", "6"]:
        file_path = "schoolbase.csv"
        col_index = int(edit) 
    elif edit in ["7", "8"]:
        file_path = "phonedirectory_students.csv"
        col_index = int(edit) - 6
    else:
        print("Invalid option.")
        return

    new_value = input("Enter new value: ")
    if edit in ["1", "2", "3"]:
        new_value = checkalpha(new_value)

    rows = []
    updated = False
    with open(file_path, "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)
        for row in reader:
            if int(row[0]) == number:
                row[col_index] = new_value
                updated = True
            rows.append(row)

    if updated:
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print("Information updated successfully for admission number ", number)
    else:
        print("Admission number not found.")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu1()

#------------------------STUDENT DATABASE TO VIEW DATA BY USER-----------------------
def fetchdata():
    idno = int(input("Enter admission number: "))
    found = False
    with open("schoolbase.csv", "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if int(row[0]) == idno:
                print("Student Details:", row)
                found = True
                break
                
    with open("phonedirectory_students.csv", "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if int(row[0]) == idno:
                print("Phone Details:", row)
                break
    
    if not found:
        print("Admission number not found.")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu1()
        
#-----------------------STUDENT DATABASE TO DELETE DATA BY USER--------------
def deldata():
    number = int(input("Enter admission number whose record is to be deleted: "))
    
    # Delete from schoolbase.csv
    rows = []
    deleted = False
    with open("schoolbase.csv", "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)
        for row in reader:
            if int(row[0]) == number:
                deleted = True
            else:
                rows.append(row)

    if deleted:
        with open("schoolbase.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        # Delete from phonedirectory_students.csv
        rows = []
        with open("phonedirectory_students.csv", "r", newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
            rows.append(header)
            for row in reader:
                if int(row[0]) != number:
                    rows.append(row)
                    
        with open("phonedirectory_students.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
            
        print("Record deleted successfully for admission number ", number)
    else:
        print("Admission number not found.")
        
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu1()

#------------------MENU 1 FOR ADMIN FOR EDITING STUDENT DATABASE---------
def menu1():
    print("\nWELCOME TO LVIS DEAR ADMIN! WHAT WOULD YOU LIKE TO DO?")
    print("You are now using student database of LVIS")
    print("1. Update data")
    print("2. Add data")
    print("3. Display record")
    print("4. Delete data")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        updatedata()
    elif choice == 2:
        adddata()
    elif choice == 3:
        fetchdata()
    elif choice == 4:
        deldata()
    elif choice == 5:
        print("Logging out...")

#--------------------CODE TO UPDATE DATA IN ADMIN BASE BY USER-----------
def updatedata1():
    print("What do you want to update in employee database?")
    print("1. Name\n2. Subject\n3. Salary\n4. Address\n5. Year of joining\n6. Phone number\n7. Class Teacher Details")
    
    number = int(input("Enter employee number: "))
    edit = input("Enter the respective number of information you wanted to update: ")

    if edit in ["1", "2", "3", "4", "5", "7"]:
        file_path = "adminbase.csv"
        if edit == "1": col_index = 1
        elif edit == "2": col_index = 2
        elif edit == "3": col_index = 3
        elif edit == "4": col_index = 4
        elif edit == "5": col_index = 5
        # "7" is a special case handled below
    elif edit == "6":
        file_path = "phonedirectory_employees.csv"
        col_index = 1
    else:
        print("Invalid option.")
        return

    rows = []
    updated = False

    if edit == "7":
        new_value_cl = input("Enter Class Teacher details(YES/NO): ").upper()
        if new_value_cl == 'YES':
            new_value_sec = input("Enter Section Name: ")
        else:
            new_value_sec = '-'
        
        with open(file_path, "r", newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
            rows.append(header)
            for row in reader:
                if int(row[0]) == number:
                    row[6] = new_value_cl
                    row[7] = new_value_sec
                    updated = True
                rows.append(row)
    else:
        new_value = input("Enter new value: ")
        if edit in ["1", "2"]:
            new_value = checkalpha(new_value)

        with open(file_path, "r", newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
            rows.append(header)
            for row in reader:
                if int(row[0]) == number:
                    row[col_index] = new_value
                    updated = True
                rows.append(row)

    if updated:
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print("Information updated successfully for employee number ", number)
    else:
        print("Employee number not found.")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu2()

#--------------------CODE TO ADD DATA IN ADMIN BASE BY USER--------------
def adddata1():
    records = int(input("How many records do you want to enter? "))
    new_admin_data = []
    new_phone_data = []
    for _ in range(records):
        admisn = int(input("EMPLOYEE NUMBER: "))
        employee_name = input("NAME OF EMPLOYEE: ")
        employee_name = checkalpha(employee_name)
        sub_name = input("SUBJECT: ")
        sub_name = checkalpha(sub_name)
        sal = int(input("SALARY: "))
        address = input("HOME ADDRESS: ")
        year = int(input("YEAR OF JOINING: "))
        teacher = input("CLASS TEACHER(YES/NO): ").upper()
        sec = input("SECTION NAME: ") if teacher == 'YES' else '-'
        e_phone = int(input("EMPLOYEE'S PHONE NUMBER: "))
        
        new_admin_data.append([admisn, employee_name, sub_name, sal, address, year, teacher, sec])
        new_phone_data.append([admisn, e_phone])

    with open("adminbase.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(new_admin_data)
        
    with open("phonedirectory_employees.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(new_phone_data)
        
    print(records, "records were added successfully.")
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu2()

#--------------------CODE TO DELETE DATA IN ADMIN BASE BY USER-----------
def deldata1():
    number = int(input("Enter employee number whose record is to be deleted: "))
    
    # Delete from adminbase.csv
    rows = []
    deleted = False
    with open("adminbase.csv", "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)
        for row in reader:
            if int(row[0]) == number:
                deleted = True
            else:
                rows.append(row)

    if deleted:
        with open("adminbase.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        # Delete from phonedirectory_employees.csv
        rows = []
        with open("phonedirectory_employees.csv", "r", newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
            rows.append(header)
            for row in reader:
                if int(row[0]) != number:
                    rows.append(row)
                    
        with open("phonedirectory_employees.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
            
        print("Record deleted successfully for employee number ", number)
    else:
        print("Employee number not found.")
        
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu2()

#--------------------CODE TO VIEW DATA IN ADMIN BASE BY USER-------------
def fetchdata1():
    idno = int(input("Enter employee number: "))
    found = False
    with open("adminbase.csv", "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if int(row[0]) == idno:
                print("Employee Details:", row)
                found = True
                break
                
    with open("phonedirectory_employees.csv", "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if int(row[0]) == idno:
                print("Phone Details:", row)
                break
    
    if not found:
        print("Employee number not found.")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu2()

#--------------------MENU 2 FOR ADMIN FOR EDITING EMPLOYEE DATABASE-----
def menu2():
    print("\nWELCOME TO LVIS DEAR ADMIN! WHAT WOULD YOU LIKE TO DO?")
    print("You are now using employee database of LVIS")
    print("1. Update data")
    print("2. Add data")
    print("3. Display record")
    print("4. Delete data")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        updatedata1()
    elif choice == 2:
        adddata1()
    elif choice == 3:
        fetchdata1()
    elif choice == 4:
        deldata1()
    elif choice == 5:
        print("Logging out...")

#----------------------FAQ PAGE TO SCROLL THOUGH FOR PARENTS-------------
def faq():
    print("WELCOME TO FAQ PAGE! HERE YOU CAN SEE FREQUENTLY ASKED QUESTIONS BY OTHER PARENTS")
    faq_content = """
1. What measures have been taken towards anti-bullying in LVIS? Is the school safe and secure for my ward? -ANITA SHUKLA
(A) Thanks Anita for the question. The schools has teachers in each and every corridor and class. There are various service clubs and councellors who hold meetings every now and then. Moreover, our school is CCTV protected.
2. Does the school promote co-curricular activities? -ALKA SINGH
(A) Thanks Alka for the question. There are many co-curricular activities, two periods alotted for games per week. There are many interschool and interhouse competitions in all fields for children to harness their hidden talents!.
3. Is there any system for scholarship in LVIS for academic achievers? -RAJEEV SAINI
(A) Thanks Rajeev for the question. LVIS gives scholarship to students who perform exceptionally well in class 10 boards and olympiad winners.
4. Can there be change for bus route for my ward as they reach home very late with current bus? -Parent
(A) Respected parents, yes there can be change in bus route for your ward but certain procedures have to be followed. Please talk to transportation incharge in Wing-A. Required action will be taken on time. If not, kindly email me on lvisfaq@gmail.com
5. Can fee be paid online for my ward? -NAVNEET MATHUR 
(A) Respected parent, fees can be paid online for your ward using our website www.lviscampuscare.com
FOR ANY FURTHER QUERY CONTACT US ON lvisfaq@gmail.com or GIVE US A CALL(+91 9834440094).
"""
    with open("FAQ.txt", 'w+') as page:
        page.write(faq_content)
    
    with open("FAQ.txt", 'r') as page:
        print(page.read())

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu3()

#----------------------APPLICATION/COMMENT/REQUEST DROP FOR PARENTS--------------------------
def application():
    print("WELCOME TO LVIS APPLICATION PAGE. YOU CAN WRITE AN APPLICATION/COMMENT/REQUEST FOR THE SCHOOL.")
    admissiono = int(input("Enter your wards' admission number: "))
    p = input("To the Principal/Transport dept/Class Teacher/Academic head? ")
    content = input("Please write your application/comment/request here: ")
    
    with open("applicationpg.txt", 'a+') as page2:
        page2.write(f"Admission No: {admissiono}\n")
        page2.write(f"To: {p}\n")
        page2.write(f"Content: {content}\n--------------------\n")

    print("Thank you for writing your views. Required action will be taken soon by the respective department.")
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu3()

#----------------------VIEWING DATA AS A PARENT--------------------------
def fetchdata2():
    idno = int(input("Enter admission number: "))
    found = False
    with open("schoolbase.csv", "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            if int(row[0]) == idno:
                print("Student Details:", row)
                found = True
                break
                
    if not found:
        print("Admission number not found.")
    else:
        with open("phonedirectory_students.csv", "r") as f:
            reader = csv.reader(f)
            next(reader) # Skip header
            for row in reader:
                if int(row[0]) == idno:
                    print("Phone Details:", row)
                    break
    
    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() == 'y':
        menu3()

#----------------------MENU 3 FOR PARENTS FOR VIEWING STUDENT DATABASE---
def menu3():
    print("\nWELCOME TO LVIS DEAR PARENT! WHAT WOULD YOU LIKE TO DO?")
    print("1. View data for your ward")
    print("2. View FAQ about our school")
    print("3. Leave comment/request/application")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        fetchdata2()
    elif choice == 2:
        faq()
    elif choice == 3:
        application()
    elif choice == 4:
        print("Logging out...")

#--------------------------------MAIN FUNCTION---------------------------------------
def main():
    # Check if CSV files exist, if not, create them with sample data
    if not os.path.exists("schoolbase.csv"):
        initialize_csv_files()

    #--------------------------------INFORMATION ABOUT SCHOOL-STARTING CODE---------------------------------------
    print("--------------------------------------------------------------------------------------------------------")
    print("WELCOME TO LOTUS VALLEY SCHOOL !")
    intro_content = """The Lotus Valley International School campus is strategically designed to provide an ideal and secure environment for its students.
Our school believes in harnessing children's talent and providing them with platform to nurture it
Every student is treated as an individual with distinctive learning inclination and unique ability.
The lotus underlines Lotus Valley International School's central philosophy of eliciting the best from each student so that all can rise above the quagmire of modern day negativity and pessimism, just as the lotus thrusts itself upwards from the mire in an act of beautiful transcendence.
We embrace the natural path of education in a green and peaceful environment.
"""
    with open("intro.txt", 'w+') as i:
        i.write(intro_content)
    
    with open("intro.txt", 'r') as i:
        print(i.read())

    print("Lotus Valley is an all rounder school and there is no field in which students haven't proven their capability. The teachers at Lotus Valley put countless hours of hardwork for students to succeed.")
    print("Our school is proud of our young achievers!")
    
    #---------------CLASS 12 GRAPH-------------------------------
    def stats():
        objects = ("HUMANITIES", "SCIENCE", "COMMERCE")
        y_pos = np.arange(len(objects))
        performance = [99, 98.8, 96.5]
        plt.barh(y_pos, performance, color='r')
        plt.yticks(y_pos, objects)
        plt.xlabel('PERCENTAGE')
        plt.title("CLASS 12 SUCCESS RESULTS")
        plt.show()

    #-----------------CLASS 10 GRAPH-------------------------------
    def cbse():
        objects = ("SOCIAL SCIENCE", "MATHEMATICS", "SCIENCE", "ENGLISH COMM", "HINDI-B", "FRENCH", "GERMAN", "FOUNDATION OF IT", "HOME SCIENCE", "HINDUSTANI MUSIC", "PAINTING")
        y_pos = np.arange(len(objects))
        performance = [100, 100, 100, 100, 100, 100, 100, 100, 98, 95, 100]
        plt.barh(y_pos, performance)
        plt.yticks(y_pos, objects)
        plt.xlabel('PERCENTAGE')
        plt.title("CLASS 10 SUCCESS RESULTS")
        plt.show()

    #----------------CHOICE TO SEE THE GRAPH--------------------------
    graph = input("Press 'y' to see success rate of LVIS: ")
    if graph.lower() == 'y':
        print("CONGRATULATIONS TO OUR YOUNG ACHIEVERS !")
        b = input("Press '10' to see cbse result of class 10 or '12' to see cbse result of class 12: ")
        if b == '12':
            stats()
        elif b == '10':
            cbse()

    #---------------------PART-1 LOGGING IN----------------------------------
    a = input("\nDo you want to log in (y/n)? ")
    if a.lower() == 'y':
        user = input("Staff/Parent: ").title()
        if user == "Staff":
            code = input("Enter the code for 'Staff': ")
            # code for staff is 0893LVN22_126
            if code == "0893LVN22_126":
                choice = input("To access student database press '1'. To access staff database press '2': ")
                if choice == '1':
                    menu1()
                elif choice == '2':
                    menu2()
            else:
                print("Incorrect code. Access denied.")
        elif user == "Parent":
            code = input("Enter the code for 'Parents': ")
            # code for parents is P0822LVN1910
            if code == "P0822LVN1910":
                menu3()
            else:
                print("Incorrect code. Access denied.")

if __name__ == "__main__":
    main()