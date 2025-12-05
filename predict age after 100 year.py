#ask user to enter their name and thier age print addressed them that tells them year that they will turn 100 years old

name=input("enter your name: ").capitalize
age=int(input("enter your age: " ))
n=100-age
print("after",n,"years you will be 100 years old")
year=int(input("enter current year: "))
f_year=year+n
print("at",f_year,"you will be 100 years old")