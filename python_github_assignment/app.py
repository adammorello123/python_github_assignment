print("Welcome to my Python program!")
hours = input("How many hours did you study today? ")
# Convert input to float
hours = float(hours)
# Calculate weekly hours
weekly_hours = hours * 7
# Display result
print(f"You are on track to study {weekly_hours} hours this week.")
# message about study hours
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Calculate weekly hours