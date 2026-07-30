while True:
    print("\n1. Even or Odd Checker")
    print("2. Exit")
    
    choice = input("Enter choice (1 or 2): ")
    
    while choice not in ["1", "2"]:
        print("Invalid!")
        choice = input("Enter choice (1 or 2): ")
    
    if choice == "2":
        print("Goodbye Thanks for using!")
        break
    
    n1 = int(input("Enter your Number: "))
    
    if n1 < 0:
        print("Invalid! Negative number")
    elif n1 % 2 == 0:
        print("Even")
    else:
        print("Odd")