# User input is demonstrated by inputting name, age and two numbers
name = str(input("What is your name: "))
age = int(input("What is your age: "))
num_brothers = int(input("How many brothers do you have? "))
num_sisters = int(input("How many sisters do you have? "))

total_siblings = num_brothers + num_sisters 

print(name + ", you are " + str(age) + " years old and you have " + str(total_siblings) + " siblings.")

def reservation ():
    if family > 4:
        return "You have a large family."
    else:
        return "You have a small family."     

family = total_siblings + 3

print ("Your family has " + str(family) + " members. So I would say " + reservation())

def add():
    return num_brothers + num_sisters
def subtract():
    return num_brothers - num_sisters
def multiply():
    return num_brothers * num_sisters
def divide():
    return num_brothers / num_sisters if num_sisters != 0 else "Cannot divide by zero."

print ("How many siblings are there? " + str(add()))
print ("What is the difference in the number of siblings? " + str(subtract()))
print ("If we multiplied the siblings, how many would there be? " + str(multiply()))
print ("If we divided the siblings, how many would there be? " + str(int(divide())))