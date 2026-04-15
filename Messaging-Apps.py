try:
    with open("message.txt","x") as file:
        content = file.read
        print("File created successfully")
except FileExistsError:
    print("File already exist")

    while True:
        print("\nSimple messaging App")
        print("A.Send message")
        print("B.View message")
        print("C.Exit")

        choice = input("Enter Choice: ").upper()

        if choice == "A":
            with open("message.txt", "a") as file:
                message = input("Enter your message: ")
                file.write(message)
        elif choice == "B":
            with open("message.txt","r") as file:
                print(file.read())
        elif choice == "C":
            print("Exit")
            break
        else:
            print("Invalid choice, please try again!")
