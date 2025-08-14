#!/usr/bin/env python3
import sys
import datetime

print("Hello from Jenkins Pipeline + Python!")
print(f"Python version: {sys.version}")
print(f"Current date and time: {datetime.datetime.now()}")

# Quick calculation
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(f"Sum of {numbers} is {total}")
