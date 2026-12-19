while True:
    print("\n1. Prime Check & Factors")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Number Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input!")
        continue

    if ch == 1:
        n = int(input("Enter number: "))
        count = 0
        print("Prime factors:", end=" ")
        for i in range(2, n + 1):
            if n % i == 0:
                print(i, end=" ")
                count += 1
        print("\nPrime" if count == 1 else "\nNot Prime")

    elif ch == 2:
        n = input("Enter number: ")
        s = sum(int(x) ** len(n) for x in n)
        print("Armstrong" if s == int(n) else "Not Armstrong")
        print("Palindrome" if n == n[::-1] else "Not Palindrome")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        x, y = a, b
        while b:
            a, b = b, a % b
        print("GCD =", a)
        print("LCM =", (x * y) // a if a else 0)

    elif ch == 4:
        n = int(input("Enter rows: "))
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    elif ch == 6:
        print("Program Ended")
        break

    else:
        print("Invalid choice!")
        continue
        