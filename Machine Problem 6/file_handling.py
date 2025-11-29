class File():
    def __init__(self, file_name):
        self.file_name = file_name
    
    def table_form(self, row_str, file_size):
        if file_size == 0:
            self.append_file(row_str, None)
        else:
            row_lines = row_str.split('\n')
            data_row = row_lines[1] if len(row_lines) > 1 else row_lines[0]
            self.append_file(data_row, None)

    def append_file(self, content, style):

        if style == 'CSV':
            values_only = ",".join(str(value) for value in content.values())

            with open(self.file_name, 'a') as file:
                file.write(values_only + "\n")

        elif style == 'LISTED':
            with open(self.file_name, 'w') as file:
                for proj in content:
                    file.write(f"Priority: {proj['Priority']}\n")
                    file.write(f"Title: {proj['Title']}\n")
                    file.write(f"ID: {proj['ID']}\n")
                    file.write(f"Size: {proj['Size']}\n")
                    file.write("-" * 25 + "\n")

        else:
            with open(self.file_name, 'a') as file:
                file.write(content + "\n")
        
    def read_file(self):
        file = open(self.file_name, 'r')
        read_file = file.read()
        print(read_file)
        file.close()