from prettytable import PrettyTable 

table = PrettyTable(["Name", "Age", "City", "School", "Course"])
headers =["Name", "Age", "City", "School", "Course"]

people_detail = []

def write_file():
    file = open("database_2.txt", "w")
    file.write(str(table))
    file.close()

def read_file():
    file = open("database_2.txt", "r")
    content = file.read()
    print(content)
    file.close()

def main():
    while True:
        print(f"***User {len(table.rows)+1}***")
        for i in range(len(headers)):
            temp_detail = str(input(f"Enter {headers[i]}: "))
            people_detail.append(temp_detail)

        table.add_row(people_detail)
        people_detail.clear()
        print("\nData added to the database...")
        write_file()

        while True:
            should_repeat = input("Input another (Y/N)?: ").strip().upper()
            
            if should_repeat == 'N':
                print("Printing table...")
                read_file()
                exit()
            elif should_repeat == 'Y':
                break
            else:
                print("ERROR! Only enter Y/N!")

if __name__ == "__main__":
    main()