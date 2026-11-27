import requests

response =requests.get('https://api.github.com')
print(response.status_code)
age=25
name="John Doe"
if age>18:
    print(f"{name}is an adult")
else :
    print(f"{name} is an not adult")    
name="yadunandank/@.com"
print(name)
print(name.strip("@.com"))   
if name and True:
    print("name is valid")
else:
    print("Name is invalid")
for i in range(1,11):
    print(i)    
my_list=["alice","bob","123",34,"hello"]
for item in my_list:
    print(item)
name=my_list[4]
print(name) 
my_list[4]="yadu"
for item in my_list:
    print(item)
my_list.append("new_item")
for item in my_list:
    print(item)
my_list.remove("bob")
for item in my_list:        
    print(item)
numbers = [10, 15, 15, 25, 30, 20]
for num in numbers:
    if num==15:
        numbers.remove(num)
print(numbers)        
numbers=[num for num in numbers if num!=15]
for num in numbers:
    print(num)