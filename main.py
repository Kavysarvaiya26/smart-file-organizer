from organizer import organize_folder

print("===== SMART FILE ORGANIZER =====")

while True:
    user = input("\nEnter folder path (0 to exit): ")

    if user == "0":
        break

    print("1. Organize files")
    print("2. Preview only")

    choice = input("Enter choice: ")

    if choice == "1":
        organize_folder(user)

    elif choice == "2":
        organize_folder(user, preview=True)

    else:
        print("Invalid choice!")