import projects
import schedules

project = projects.Projects()
schedule = schedules.Schedule()

class Main():
    def __init__(self):
        pass

    @classmethod
    def main(self):

        while True:    
            try:
                self.display_menu()
                choice = int(input("\nWhat do you want to do? (1-5): "))

                match choice:
                    case 1:
                        try:
                            user_id = int(input("Enter Project ID: "))
                            title = str(input("Enter Project Title: "))
                            size = int(input("Enter Project Size: "))

                            while True:
                                priority = int(input("Enter Project Priority (1-5): "))
                                if 1 <= priority <= 5:
                                    break
                                else:
                                    print("Priority must be between 1 and 5. Please try again.")

                            project.input_project_details(user_id, title, size, priority)

                            print("\nDetails Saved! \nReturning to Main Menu in 3s...\n")

                        except Exception as e:
                            print("ERROR! An error occurred while inputting project details!")

                    case 2:
                        try:
                            print("1. One Project")
                            print("2. Completed Projects")
                            print("3. All Projects")

                            view_choice = int(input("Which Project to view?: "))
                            print

                            match view_choice:
                                case 1:
                                    print("*" * 25 + "\nSPECIFIC VIEW")
                                    project.view_projects('SPECIFIC')
                                case 2:
                                    print("*" * 25 + "\nCOMPLETED PROJECTS VIEW")
                                    project.view_projects('COMPLETED')
                                case 3:
                                    print("*" * 25 + "\nALL PROJECTS")
                                    project.view_projects('ALL')
                                    
                        except Exception as e:
                            print(e)
                            print("Returning to Main Menu...")

                    case 3:
                        try:
                            print("1. Create Schedule")
                            print("2. View Schedule")

                            schedule_choice = int(input("What to do with Schedule?: "))

                            match schedule_choice:
                                case 1:
                                    schedule.create_schedule()
                                    print("Schedule Saved! \n Returning to Main Menu in 3s...")

                                case 2:
                                    print("*" * 25 + "\nScheduled View")
                                    schedule.view_schedule()
                                    print()
                        except Exception as e:
                            print(e)
                            print("Returning to Main Menu...")
                    case 4:
                        print("Getting Project...")
                        schedule.get_next_project()
                    case 5:
                        print("Exiting Program...")
                        break

            except Exception as e:
                print("ERROR! Please type the numbers of the given choices! ")


    def display_menu():
        print("1. Input Project Details")
        print("2. View Projects")
        print("3. Schedule Projects")
        print("4. Get a project")
        print("5. Exit")

if __name__ == "__main__":
    Main.main()