#!/usr/bin/env python3
import random
import time

print("=== Jenkins Python Demo ===")
print("Starting test run...")

# Simulate build steps
for i in range(1, 4):
    print(f"Step {i} in progress...")
    time.sleep(1)

# Random success/failure
result = random.choice(["SUCCESS", "FAILURE"])
print(f"Build result: {result}")

if result == "FAILURE":
    raise SystemExit("Build failed in Python script!")
else:
    print("All steps completed successfully!")
