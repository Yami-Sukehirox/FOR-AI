def greet():
    print("Hello World!")
    print("Welcome to Pyhton")

# Call the function
greet()

# Function syntax
def function_name():
    # Code goes here
    # Must be indented
    pass

# Key parts:
# def - keyword that creates a function
# Function name followed by parentheses ()
# Colon : to start the function body
# Indented code block (the function body)


# Naming functions
# Good names
def calculate_total():
    pass

def send_email():
    pass

def validate_password():
    pass

# Bad names
def func1():  # Not descriptive
    pass

def Calculate():  # Should be lowercase
    pass


# Calling functions
def say_goodbye():
    print("Goodbye!")
    print("See you later!")

# Call it multiple times
say_goodbye()
say_goodbye()
say_goodbye()


# Functions logic
def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

# Use the function
check_weather()