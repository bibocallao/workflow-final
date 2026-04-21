from dotenv import dotenv_values
import os

env_file = os.getenv("APP_ENV", "development")
config = dotenv_values(f'.env.{env_file}')

print(f"Running in: {config['APP_ENV']}")
print(f"Message: {config['MESSAGE']}")

def greet():
    print(f"Running in: {config['APP_ENV']}")
    print(f"Message: {config['MESSAGE']}")

def add(a, b):
    return a + b

greet()
print(f"2 + 2 = {add(2, 2)}")

def multiply(a, b):
    return a * b

print(f"3 x 3 = {multiply(3, 3)}")