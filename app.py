from dotenv import dotenv_values
import os

env_file = os.getenv("APP_ENV", "development")
config = dotenv_values(f'.env.{env_file}')

print(f"Running in: {config['APP_ENV']}")
print(f"Message: {config['MESSAGE']}")