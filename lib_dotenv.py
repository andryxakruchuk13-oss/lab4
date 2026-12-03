import os
from dotenv import load_dotenv
def f_dotenv():
    open(".env", "w").write("NAME=Student\n")
    load_dotenv()
    print(f"Dotenv: NAME = {os.getenv('NAME')}")