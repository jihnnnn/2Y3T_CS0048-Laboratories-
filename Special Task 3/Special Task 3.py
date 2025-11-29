import time
def score_validation(score_input, MAX_SCORE):
    while True:
        try:
            score = int(input(score_input))
            if score > MAX_SCORE:
                print(f"ERROR! Score cannot exceed {MAX_SCORE}!")
            elif score < 0:
                print("ERROR! Score cannot be lower than 0!")
            else:
                return score
        except ValueError:
            Messages.error_message("Enter a valid integer as score!")

class StudentRecord:
    def __init__(self):
        self.students = {}

    def add_student(self):
        Messages.title("ADDING NEW STUDENT RECORD")
        name = str(input("Enter Student Name: "))
        id = str(input("Enter Student ID: "))

        # Check for duplicates in student id
        id_checker = self.students.get(id)
        if id_checker:
            Messages.error_message("Student ID already in record!", 3)
            return
        
        # Check if the score is within the limit
        quiz = score_validation("Enter Quiz Score (Max: 20): ", 20)
        mid = score_validation("Enter Mid-term Score (Max: 40): ", 40)
        finals = score_validation("Enter Finals Score (Max: 40): ", 40)

        student_data = {
            "name" : name,
            "id" : id,
            "quiz" : quiz,
            "mid" : mid,
            "finals" : finals 
        }

        self.students[id] = student_data
        time.sleep(1)
        print("Record has been saved successfully!")
    
    def search_student(self):
        Messages.title("SEARCH STUDENT")
        search_id = input("Search Student ID: ")
        student = self.students.get(search_id)
        if student:
            Messages.student_details(student)
        else:
            print("No Student is found in the record.")
    
    def delete_student(self):
        Messages.title("DELETE RECORD OF STUDENT")
        search_id = input("Remove Student ID: ")
        student = self.students.get(search_id)
        if student:
            del self.students[search_id]
        else:
            print("No Student is found in the record.")
    
    def update_student(self):
        Messages.title("UPDATE STUDENT RECORD")
        update_id = input("Update Student ID: ")
        student = self.students.get(update_id)
        if student:
            name = student['name']
            print(f"Updating record for {name}")
            
            # Check if the score is within the limit
            quiz = score_validation("New Quiz Score (Max: 20): ", 20)
            mid = score_validation("New Mid-term Score (Max: 40): ", 40)
            finals = score_validation("New Finals Score (Max: 40): ", 40)

            self.students[update_id].update({
                "name" : name,
                "id" : update_id,
                "quiz" : quiz,
                "mid" : mid,
                "finals" : finals 
            })
        else:
            print("No Student is found in the record.")
        time.sleep(1)
        print("Record has been updated successfully!")

    def display_record(self):
        Messages.title("CLASS RECORD")
        students_population = list(self.students.values())
        for index, student in enumerate(students_population):
            Messages.student_details(student)
            if index < len(students_population) - 1: # Prevent unnecessary asterisk lines at the end 
                print("*******")

class Messages:
    @staticmethod
    def student_details(student):
        print(f"Name   : {student['name']}")
        print(f"ID     : {student['id']}")
        print(f"Quiz   : {student['quiz']}")
        print(f"Mid    : {student['mid']}")
        print(f"Finals : {student['finals']}")

    def title(message): # This just makes the asterisk headers cleaner
        print(f"*****{message}*****")

    def error_message(message, sec): # This is animated!!!
        print("\n-----------")
        print(f"ERROR! {message}")
        print(f"Returning to Main Menu in {sec} seconds.", end="", flush=True)
        
        for i in range(sec-1):
            time.sleep(1)
            print(".", end="", flush=True)
        print("\n-----------") 
        time.sleep(1)
        print() 

student = StudentRecord()

while True:
    Messages.title("CLASS RECORD")
    print('[1] - ADD NEW STUDENT')
    print('[2] - SEARCH STUDENT')
    print('[3] - DELETE STUDENT')
    print('[4] - UPDATE STUDENT')
    print('[5] - DISPLAY CLASS RECORD')
    print('[6] - EXIT')

    try:
        choice = int(input("Enter choice: "))
        if choice not in range(1, 7):
            Messages.error_message("Please enter only 1-6!", 3)
            continue
        else:
            match (choice):
                case 1:
                    student.add_student()
                case 2:
                    student.search_student()
                case 3:
                    student.delete_student()
                case 4:
                    student.update_student()
                case 5:
                    student.display_record()
                case 6:
                    break
            time.sleep(1)
            print()
    except ValueError:
        Messages.error_message("Please enter only 1-6!", 3)
        continue

print("Exiting Program...")
time.sleep(3)