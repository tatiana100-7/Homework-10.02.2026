def ask_password():
    correct_password = "password"
    attempts = 3

    for i in range(attempts):
        password = input()
        if password == correct_password:
            print("Пароль принят")
            return  

    print("В доступе отказано")

if __name__ == "__main__":
    ask_password()