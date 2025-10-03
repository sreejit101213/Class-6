subject = input("Enter the subject name : ")

if subject == "Math":
    Math = int(input("Enter the marks scored in Maths : "))
    print("Marks scored in Maths is :", Math)

elif subject == "Science":
    Science = int(input("Enter the marks scored in Science : "))
    print("Marks scored in Science is :", Science)

elif subject == "English":
    English = int(input("Enter the marks scored in English: "))
    print("Marks scored in English is : ", English)
else:
    print("Invalid Subject")