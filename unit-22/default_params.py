
# Function with a default parameter
def greet_student(name, course="Python"):
    message = f"Hello, {name}! Welcome to {course}."
    return message


# Calling the function without overriding the default parameter
result1 = greet_student("Adesina")
print(result1)

# Calling the function while overriding the default parameter
result2 = greet_student("Samuel", "JavaScript")
print(result2)
