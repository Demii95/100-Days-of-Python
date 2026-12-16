programming_dictionary={
    "Bug": "An error in a program that prevents the program from running as expected",
    "Function": "A piece of code that you can call over and over again"
}
# print(programming_dictionary["Function"])

programming_dictionary["Loop"] = "The action of doing something over and over again"
print(programming_dictionary)

#looping through a dictionary gives the key
for key in programming_dictionary:
    print(key)
    print(programming_dictionary[key])