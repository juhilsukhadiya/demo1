import datetime,time,math,random,uuid

def datetime_menu():
    print("\n1. Current Date")
    print("2. Date Difference")
    print("3. Date Format")
    print("4. Stopwatch")
    print("5. Countdown")

    c = input("Enter Choice: ")

    if c == "1":
        print(datetime.datetime.now())

    elif c == "2":
        d1 = datetime.date.fromisoformat(input("Date 1: "))
        d2 = datetime.date.fromisoformat(input("Date 2: "))
        print("Difference:", abs((d2-d1).days), "Days")

    elif c == "3":
        print(datetime.datetime.now().strftime("%d-%m-%Y"))

    elif c == "4":
        input("Press Enter to Start")
        start = time.time()
        input("Press Enter to Stop")
        print("Time:", round(time.time()-start, 2), "Seconds")

    elif c == "5":
        n = int(input("Enter Seconds: "))
        while n > 0:
            print(n)
            time.sleep(1)
            n -= 1
        print("Done!")

def math_menu():
    print("\n1. Factorial")
    print("2. Compound Interest")
    print("3. Trigonometry")
    print("4. Area")

    c = input("Enter Choice: ")

    if c == "1":
        n = int(input("Enter Number: "))
        print("Factorial:", math.factorial(n))

    elif c == "2":
        p = float(input("Principal: "))
        r = float(input("Rate: "))
        t = float(input("Time: "))
        amount = p * (1 + r/100) ** t
        print("Amount:", round(amount, 2))

    elif c == "3":
        d = float(input("Enter Degree: "))
        r = math.radians(d)
        print("Sin:", round(math.sin(r), 3))
        print("Cos:", round(math.cos(r), 3))
        print("Tan:", round(math.tan(r), 3))

    elif c == "4":
        print("1. Circle")
        print("2. Rectangle")
        print("3. Triangle")

        s = input("Enter Shape: ")

        if s == "1":
            r = float(input("Radius: "))
            print("Area:", math.pi * r * r)

        elif s == "2":
            l = float(input("Length: "))
            w = float(input("Width: "))
            print("Area:", l * w)

        elif s == "3":
            b = float(input("Base: "))
            h = float(input("Height: "))
            print("Area:", 0.5 * b * h)

def random_menu():
    print("\n1. Random Number")
    print("2. Random List")
    print("3. Password")
    print("4. OTP")

    c = input("Enter Choice: ")

    if c == "1":
        print("Number:", random.randint(1, 100))

    elif c == "2":
        n = int(input("Enter Size: "))
        numbers = []

        for i in range(n):
            numbers.append(random.randint(1, 100))

        print("List:", sorted(numbers))

    elif c == "3":
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        password = ""

        for i in range(8):
            password += random.choice(chars)

        print("Password:", password)

    elif c == "4":
        print("OTP:", random.randint(100000, 999999))

def file_menu():
    print("\n1. Create")
    print("2. Write")
    print("3. Read")
    print("4. Append")

    c = input("Enter Choice: ")
    name = input("Filename: ")

    if c == "1":
        open(name, "w").close()
        print("File Created!")

    elif c == "2":
        data = input("Enter Data: ")
        with open(name, "w") as f:
            f.write(data)
        print("Data Written!")

    elif c == "3":
        with open(name, "r") as f:
            print(f.read())

    elif c == "4":
        data = input("Enter Data: ")
        with open(name, "a") as f:
            f.write("\n" + data)
        print("Data Added!")

def main():
    while True:
        print("\n===== MULTI UTILITY TOOLKIT =====")
        print("1. DateTime")
        print("2. Math")
        print("3. Random")
        print("4. UUID")
        print("5. File Handling")
        print("6. Exit")

        c = input("Enter Choice: ")

        if c == "1":
            datetime_menu()

        elif c == "2":
            math_menu()

        elif c == "3":
            random_menu()

        elif c == "4":
            print("UUID:", uuid.uuid4())

        elif c == "5":
            file_menu()

        elif c == "6":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()