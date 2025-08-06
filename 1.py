from datetime import datetime

# Get current date and time
now = datetime.now()

# Format it nicely
formatted = now.strftime("%Y-%m-%d %H:%M:%S")

print("Current Date and Time:", formatted)

