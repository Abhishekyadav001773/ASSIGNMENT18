# Write a python program to store your own information {name, age, gender, so on..}

my_info={
    "name=":"Abhishek",
    "Age=":23,
    "Gender=":"male",
    "Email=":"yadavabhishek1881@gmail.com",
    "occupation=":"Student"

}

print ("Student information-:")
for key,value in my_info.items():
    print (f"{key},{value}")
