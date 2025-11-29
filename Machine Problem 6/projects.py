import file_handling
import schedules
import os

class Projects:
    def __init__(self):
        self.project_file = file_handling.File("projects.txt")
        self.schedule_file = file_handling.File("schedule.txt")
        self.completed_file = file_handling.File("completed.txt")
        self.projects = []

    def input_project_details(self, proj_id, title, size, priority):
        self.projects = {
            "id" : proj_id,
            "title" : title,
            "size" : size,
            "priority" : priority
        }

        # Check if File exists, otherwise create new file!
        if not os.path.exists(self.project_file.file_name):
            open(self.project_file.file_name, 'w').close()

        self.project_file.append_file(self.projects, 'CSV')

    def view_projects(self, view):
        view = str(view).upper()

        if view == 'SPECIFIC':
            try:
                search_id = input("Enter the Project ID to search: ").strip()

                with open(self.project_file.file_name, 'r') as file:
                    found = False
                    for line in file:
                        if line.strip() == '':
                            continue
                        parts = line.strip().split(',')
                        if parts[0] == search_id:
                            print("\nProject Found:")
                            print(f"ID: {parts[0]}")
                            print(f"Title: {parts[1]}")
                            print(f"Size: {parts[2]}")
                            print(f"Priority: {parts[3]}")
                            found = True
                            break
                    print("-" * 25)

                    if not found:
                        print("Project ID not found.")

            except Exception as e:
                print("Error viewing specific project:", e)

        elif view == 'COMPLETED':
            try:
                completed_path = self.completed_file.file_name

                if not os.path.exists(completed_path):
                    print("No completed projects found.")
                    return

                with open(completed_path, 'r') as file:
                    content = file.read().strip()
                    if not content:
                        print("No completed projects yet.")
                    else:
                        print("Completed Projects:\n")
                        print(content)

            except Exception as e:
                print("Error reading completed projects:", e)

        elif view == 'ALL':
            self.project_file.read_file()