# to take numbers from user
number_1 = input("number 1:")
number_2 = input("number 2:")
number_3 = input("number 3:")

# to find smallest number
smallest_number = number_1

if number_2 < smallest_number:
    smallest_number = number_2
if number_3 < smallest_number:
    smallest_number = number_3

print("smallest number is:", smallest_number )