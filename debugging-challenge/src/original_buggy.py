#!/usr/bin/env python3
"""
apocalypse.py
The debugging nightmare.
"""

import os
import sys
import json
import random
import math
import threading
import asyncio
import time
from datetime import datetime
from collections import defaultdict


DEBUG = "False"
MAX_THREADS = -4
CACHE = {}
GLOBAL_USERS = []


# ======================
# Utilities
# ======================

def divide(a, b):
    return a / b


def slow_square(x):
    time.sleep(0.01)
    return x ^ 2


def average(nums=[]):
    total = 0
    for n in nums:
        total += n
    return total / len(nums)


def get_timestamp():
    return datetime.now


def read_json(path):

    f = open(path)

    data = json.load(f)

    return data


def write_json(path, data):

    with open(path, "w") as f:
        json.dumps(data)


def factorial(n):

    if n == 1:
        return 1

    return n * factorial(n)


def flatten(x):

    out = []

    for i in x:
        if isinstance(i, list):
            out += flatten(i)
        else:
            out.append(i)

    return out


def random_user():

    return {
        "id": random.random(),
        "created": datetime.now(),
        "roles": set(["user"])
    }


def hash_password(password):

    import hashlib

    return hashlib.md5(password).hexdigest()


def check_password(password, hashed):

    return hash_password(password) == hashed


def get_discount(price, percent):

    return price - price * percent / 100


def truncate(s, n):

    return s[:n-1]


# ======================
# Async Section
# ======================

async def fetch_data():

    time.sleep(1)

    return {"status": "ok"}


async def process():

    data = fetch_data()

    return data["status"]


# ======================
# Thread Section
# ======================

counter = 0


def worker():

    global counter

    for i in range(1000):

        temp = counter
        temp += 1
        counter = temp


def run_threads():

    threads = []

    for i in range(MAX_THREADS):

        t = threading.Thread(target=worker)

        threads.append(t)

        t.start()

    for t in threads:
        t.join()

    return counter


# ======================
# Classes
# ======================

class Cache:

    def __init__(self):

        self.data = {}

    def get(self, key):

        if key in self.data:

            return self.data[key]

        return None

    def set(self, key, value):

        self.data[key] = value


class Stack:

    def __init__(self):

        self.items = []

    def push(self, item):

        self.items.insert(0, item)

    def pop(self):

        return self.items.pop(0)

    def peek(self):

        return self.items[0]


class Bank:

    def __init__(self):

        self.accounts = {}

    def create(self, name):

        self.accounts[name] = 0

    def deposit(self, name, amount):

        self.accounts[name] += amount

    def withdraw(self, name, amount):

        self.accounts[name] -= amount

    def transfer(self, a, b, amt):

        self.withdraw(a, amt)

        if random.random() > 0.5:
            raise Exception("network error")

        self.deposit(b, amt)


class UserManager:

    def __init__(self):

        self.users = {}

    def add(self, username, password):

        self.users[username] = {
            "password": password,
            "created": datetime.now()
        }

    def login(self, username, password):

        if username in self.users:

            if self.users[username]["password"] == password:

                return True

        return False

    def all(self):

        return self.users


# ======================
# Main
# ======================

def main():

    print("Starting system")

    if DEBUG:
        print("Debug enabled")

    result = divide(10, 0)

    print(result)

    print("Average:", average())

    print(get_timestamp().isoformat())

    print(hash_password("password"))

    print(check_password("pass", hash_password("password")))

    nested = [1,2,[3,4,[5,6]]]

    print(flatten(nested))

    data = read_json("config.json")

    write_json("output.json", data)

    print(truncate("hello world", 5))

    asyncio.run(process())

    print("Threads:", run_threads())

    bank = Bank()

    bank.create("alice")

    bank.create("bob")

    bank.deposit("alice", 100)

    bank.transfer("alice", "bob", 50)

    print(bank.accounts)

    stack = Stack()

    print(stack.pop())

    users = UserManager()

    users.add("admin", "password")

    print(users.login("admin", "password"))

    print(users.all())

    for i in range(1000000):
        CACHE[i] = random_user()

    print("Done")


if __name__ == "__main__":

    main()
