person = {"name": "Alice", "age": 30}
print(person)                # Remove all items               # Update existing

# Add or update
person["email"] = "alice@email.com"  # Add new
person["age"] = 31    
print(person)                # Remove all items               # Update existing

# Remove items
del person["email"]              # Remove by key
age = person.pop("age")   
print(age)       # Remove and return
person.clear()   
print(person)      
if "Alice" in person:
    print(person["Alice"])  
    
reverse_person = {
    value: key
    for key, value in person.items()
}

print(reverse_person)   
numbers = [1, 2, 3, 4]

x = numbers.pop()

print(x)
print(numbers)    

counter = 10

def check():
    counter = 20
    print(counter)

check()
print(counter)        # Remove all items

def get_min_max(num):
    return min(num), max(num)

# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9)