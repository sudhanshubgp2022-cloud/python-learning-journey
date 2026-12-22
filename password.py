def main():
    
    verify_password()


def verify_password():
    
    i = 1
    while i <= 3:

        password = input("Enter password : ")

        if password == "python123":
             print("Login successful.")
             return

        print("Incorrect Password.")
        print(f"Attempts Remaining : {3-i} ")
        i += 1

    print("Access Denied.")




main()