import os
import csv
from datetime import date

class Attendance:
    
    def student_exists(self,number):
        
        if not os.path.isfile("students.csv"):
            return False

        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)  

            for row in reader:
                if row[1] == str(number):
                    return True

        return False

    def registration(self,name,number):
        file_exists=os.path.isfile("students.csv")
        self.name=name
        self.number=number
        if self.student_exists(number):
            print("Student with this roll number already exists!")
            return
        with open("students.csv" , 'a', newline="") as file:
            writer=csv.writer(file)
            if not file_exists:
                writer.writerow(["StudentName","RollNumber"])
            writer.writerow([name,number])    
        print(f"Student named {name} added to class with roll number {number}.")
    def mark_attendance(self, number, status):
        today = date.today()
        file_exists = os.path.isfile("attendance.csv")

        with open("attendance.csv", "a", newline="") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Date", "RollNumber", "Status"])
            writer.writerow([today, number, status])

        print("Attendance marked successfully.")
    def view_attendance(self):
        if not os.path.isfile("attendance.csv"):
            print("No attendance records found.")
            return

        with open("attendance.csv", "r") as file:
            reader = csv.reader(file)
            next(reader,None)
            print("\nDate        Roll No   Status")
            print("--------------------------")

            for row in reader:
                print(f"{row[0]:<12}{row[1]:<10}{row[2]}")



def main():
    system=Attendance()
    while True:
        print("ATTENDANCE REGISTER")
        print("1:Add new student to class")
        print("2:Mark Attendance")
        print("3:View Attendance")
        print("4:End class")
        choice = int(input("enter you choice:"))

        if choice==1:
            
            name=input("Enter student name:")
            number=int(input("Enter roll number:"))
            system.registration(name,number)
        elif choice==2:
            
            number=int(input("Enter roll number:"))
            status = input("Enter status (P/A): ").upper()
            if status not in ("P", "A"):
                print("Invalid status")
                continue

            system.mark_attendance(number,status)
        elif choice==3:
            system.view_attendance()
        elif choice==4:
            print("Class is ending")
            break
        else:
            ("Enter valid choice!!")

if __name__=="__main__":
     main()