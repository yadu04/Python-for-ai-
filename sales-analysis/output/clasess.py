class APIConfig:
    def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

# Create different configurations
# Using positional for required arg, named for optional
dev_config = APIConfig("sk-dev-key",model="claude", max_tokens=50)

# Using all named arguments (clearest)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

# Access the configuration
print(dev_config.model)        # gpt-3.5-turbo
print(prod_config.model)       # gpt-4
print(prod_config.max_tokens)  # 1000

class counter:
    def __init__(self):
        self.count=0
    def increment(self):
        self.count += 1

    def get_count(self):
        return self.count

counter1=counter()
print(counter1.get_count())  # 0
counter1.increment()
print(counter1.get_count())  # 1

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed=breed

    def speak(self):
        return f"{self.name} the {self.breed} barks."

naayi=Dog("Buddy","Golden Retriever")
print(naayi.name)  # Buddy
print(naayi.breed)  # Golden Retriever
print(naayi.speak())  # Buddy the Golden Retriever barks.
        