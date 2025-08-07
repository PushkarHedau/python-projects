# variable -- contains a value like a string,interger, float, boolean 

first_name = "John"
print('first_name --',first_name )

print(f"hello {first_name} !")
#strings are immutable
food = "Pizza"
email = "chota_bhaijaan@gmail.com"

#Intergers 

age = 25
height = 5
print(f"{first_name} is {age} years old and {height} feet tall.")


#floats 
weight = 70.5
print(f"{first_name} weighs {weight} kg.")

# Booleans
is_student = True
# Check if the person is a student
if is_student:
    print(f"{first_name} is a student.")
else:
    print(f"{first_name} is not a student.")

is_online = False
# Check if the person is online
if is_online:
    print(f"{first_name} is currently online.")
else:
    print(f"{first_name} is currently offline.")