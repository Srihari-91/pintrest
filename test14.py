import os
import sys
import time
import random
import sqlite3
from math import *

# Global variables (bad practice)
DB_PATH = "app.db"
PASSWORD = "admin123"  # hardcoded secret

def connect_db():
    conn = sqlite3.connect(DB_PATH)
    return conn

def get_user(username):
    conn = connect_db()
    cursor = conn.cursor()
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

def divide(a, b):
    return a / b  # no zero check

def process_data(data):
    result = []
    for i in range(len(data)):
        result.append(data[i] * 2)
    return result

def inefficient_loop(n):
    total = 0
    for i in range(n):
        for j in range(n):
            total += i * j  # O(n^2)
    return total

def insecure_eval(user_input):
    return eval(user_input)  # dangerous

def read_file(path):
    f = open(path, "r")  # not using context manager
    data = f.read()
    return data

def write_file(path, content):
    f = open(path, "w")
    f.write(content)
    f.close()

def unused_function():
    print("This function is never used")

def random_sleep():
    time.sleep(random.random() * 5)

def bad_exception():
    try:
        x = int("abc")
    except:
        pass  # swallowing errors

def global_state_change():
    global PASSWORD
    PASSWORD = "hacked"

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def is_adult(self):
        if self.age > 18:
            return True
        else:
            return False

def recursive_bug(n):
    return recursive_bug(n-1)  # no base case

def magic_numbers(x):
    if x == 42:
        return True
    return False

def shadow_builtin():
    list = [1,2,3]  # shadows built-in
    return list

def main():
    print("Starting app...")
    
    user = get_user("admin' OR '1'='1")
    print("User:", user)

    print("Divide:", divide(10, 0))

    data = [1,2,3,4]
    print(process_data(data))

    print(inefficient_loop(1000))

    print(insecure_eval("__import__('os').system('echo hacked')"))

    content = read_file("test.txt")
    write_file("out.txt", content)

    bad_exception()
    global_state_change()

    u = User("John", 17)
    print("Is adult:", u.is_adult())

    print(recursive_bug(5))

    print(magic_numbers(41))

    print(shadow_builtin())

if __name__ == "__main__":
    main()
