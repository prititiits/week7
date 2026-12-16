from datetime import datetime
from hello import say_hello

name = input("Enter your first name: ")
hour = datetime.now().hour
say_hello(hour, name)
