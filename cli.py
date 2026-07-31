# Simple CLI System Diagnostics Tool

import platform
import os

while True:
    print("\n===== SYSTEM DIAGNOSTICS TOOL =====")
    print("1. System Information")
    print("2. Current Working Directory")
    print("3. List Files")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- System Information ---")
        print("Operating System :", platform.system())
        print("OS Version       :", platform.release())
        print("Processor        :", platform.processor())

    elif choice == "2":
        print("\nCurrent Directory:")
        print(os.getcwd())

    elif choice == "3":
        print("\nFiles in Current Directory:")
        files = os.listdir()
        for file in files:
            print(file)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please try again.")