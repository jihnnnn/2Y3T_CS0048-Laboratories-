in_minutes = int(input("Enter number of Minutes: "))

remainingHours = in_minutes // 60
remainingMinutes = in_minutes % 60
print(f"Remaining hours = {remainingHours} hours")
print(f"Remaining minutes = {remainingMinutes} minutes")