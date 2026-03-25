# take marks as inputfrom user
print("Enter marks obtained in 4 subjects: ")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
hindi = int(input("hindi :"))
#math = int(input("maths :"))
#math = int(input("maths :"))

#Let's calculate the percentage of marks 
sum = math+english+science+hindi
print("sum of marks is:", sum)

percentage = (sum/400)*100

print(end="percentage =")
print(percentage,"%")