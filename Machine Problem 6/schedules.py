import file_handling
import os
from tabulate import tabulate

class Schedule:
    def __init__(self):
        self.project_file = file_handling.File("projects.txt")
        self.schedule_file = file_handling.File("schedule.txt")
        self.completed_file = file_handling.File("completed.txt")

    def create_schedule(self):
        project_file_name = self.project_file.file_name

        if not os.path.exists(project_file_name):
            print ("FILE IS MISSING!")
            return
        
        with open(project_file_name, 'r') as file:
            projects = [line.strip().split(',') for line in file if line.strip()]

        projects = [
            {
                "ID": int(row[0]),
                "Title": row[1],
                "Size" : int(row[2]),
                "Priority" : int(row[3]),
            }
            for row in projects
        ]

        sorted_projects = sorted(projects, key=lambda x: (x['Priority'], x['Size']))

        self.schedule_file.append_file(sorted_projects, 'LISTED')

    def view_schedule(self):
        self.schedule_file.read_file()

    def get_next_project(self):
        try:
            schedule_path = self.schedule_file.file_name
            completed_path = self.completed_file.file_name

            if not os.path.exists(schedule_path):
                print("No schedule file found.")
                return

            with open(schedule_path, 'r') as f:
                lines = f.readlines()

            if not lines:
                print("No projects in schedule.")
                return

            project_block = []
            remaining_lines = []

            i = 0
            while i < len(lines):
                if len(project_block) < 5:
                    project_block.append(lines[i])
                else:
                    remaining_lines = lines[i:]
                    break
                i += 1

            # Display the project
            print("Next Project:\n" + ''.join(project_block))

            # Save to completed.txt
            self.completed_file.append_file(''.join(project_block), 'DEFAULT')

            # Rewrite remaining schedule
            with open(schedule_path, 'w') as f:
                f.writelines(remaining_lines)

        except Exception as e:
            print("Error fetching next project:", e)