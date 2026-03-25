# Taking total amount as input from user
Amount =int(input("Please Enter Amount for withdraw :"))

# Calculating the number of notes of differebt denominations
note_1 = Amount//100
note_2 = (Amount%100)//50
note_3 = ((Amount%100)%50)//10
note_4 = (((Amount%100)%50)%10)//5
note_5 = ((((Amount%100)%50)%10)%5)//1


print("notes of 100 rupees", note_1)
print("notes of 50 rupees", note_2)
print("notes of 10 rupees", note_3)
print("notes of 5 rupees", note_4)
print("notes of 1 rupee", note_5)