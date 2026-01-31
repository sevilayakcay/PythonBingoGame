import random
print('Welcome to Bingo game.Lets play!')

# An array is defined to hold random numbers.
random_numbers = []

# Add ten random numbers to the array, between 1 and 20. 
# A directive is given to ensure that no number can be added more than once.

while len(random_numbers) < 10:
    number = random.randint(1,20)
    if number not in random_numbers:
        random_numbers.append(number)

# An array is defined to hold user numbers.

user_numbers = []

# The user needs to input 10 numbers from 1 to 20.
while len(user_numbers) < 10:
    input_number = int(input("Please write a number between 1 and 20:\n"))

    #If the number chosen by the user is between 1 and 20 and has not been added before, 
    # add it to the user_numbers array otherwise notify user about invalid inputs.

    if input_number not in user_numbers and input_number < 21 and input_number > 0:
        user_numbers.append(input_number)

        print(f"Number {len(user_numbers)} added successfully.")
        print(f"Numbers entered so far: {user_numbers}")
    elif input_number in user_numbers:
        print("The number you entered has already been added. Please enter another number.")
        print(f"Numbers entered so far: {user_numbers}")
    else:
        print("Invalid input.")
        print(f"Numbers entered so far: {user_numbers}")

# Write on the screen  the random numbers and the numbers choosen by user.

print(f"\nNumbers entered: {user_numbers}")
print(f"Numbers chosen randomly: {random_numbers}")

# Count the number of matching numbers between the user's choices and the random numbers array, and print the result. 
bingo_count = 0 

for i in user_numbers:
    if i in random_numbers:
        print(f"Bingo ({i})")
        bingo_count += 1

print(f"\nTotal {bingo_count} matches found.")
 




 





 





         
    
    

    

