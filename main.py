"""
Main menu for the All-in-One Python Tools application.
Provides access to calculator, physics calculator, password generator, and message encryption tools.
"""
import calculator
import physic 
import password_generator
import message_encryptor

while True:
    print("=== Main Menu ===")
    print("1 - Calculator")
    print("2 - Physics")
    print("3 - Password Generator")
    print("4 - Message Encryption")
    print("0 - Exit")
    
    choice = input("Enter your choice: ").strip()
    print("")
    
    if choice == "1":
        calculator.main()
    elif choice == "2":
        physic.main()
    elif choice == "3":
        password_generator.main()
    elif choice == "4":
        message_encryptor.main()
    elif choice == "0":
        print("Goodbye!\n")
        break
    else:
        print("Invalid choice. Try again.\n")