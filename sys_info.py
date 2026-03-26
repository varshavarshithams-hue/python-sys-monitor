import os
import platform
import datetime
import sys

print("---- SYSTEM INFO ----")
print(f"Date & Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
print(f"Hostname: {platform.node()}")
print(f"Current User: {os.getlogin() if hasattr(os, 'getlogin') else 'root'}")
print(f"Python Version: {sys.version.split()[0]}")

files = os.listdir('.')
print(f"Files in Directory ({len(files)} total):")
for f in files:
    print(f"- {f}")

# Accept user input (Requirement)
name = input("\nEnter your name to finish: ")
print(f"Hello {name}, DevOps challenge complete!")
