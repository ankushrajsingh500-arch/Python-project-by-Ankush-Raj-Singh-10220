count = 0

def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)

def list_sum(a):
    if not a:
        return 0
    return a[0] + list_sum(a[1:])

def binary_search(a, key, low=0, high=None):
    if high is None:
        high = len(a)-1
    if low > high:
        return -1
    mid = (low+high)//2
    if a[mid] == key:
        return mid
    if key < a[mid]:
        return binary_search(a,key,low,mid-1)
    return binary_search(a,key,mid+1,high)

def add(a, b=10):
    return a+b

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. List Sum")
    print("4. Binary Search")
    print("5. Data Pipeline")
    print("6. Exit")

    try:
        ch = int(input("Enter choice: "))
        count += 1

        if ch == 1:
            n = int(input("Enter n: "))
            print([fib(i) for i in range(n)])

        elif ch == 2:
            n = int(input("Enter number: "))
            print("Factorial:", fact(n))

        elif ch == 3:
            a = list(map(int, input("Enter numbers: ").split()))
            print("Sum:", list_sum(a))

        elif ch == 4:
            a = sorted(list(map(int, input("Enter numbers: ").split())))
            key = int(input("Enter search value: "))
            print("Index:", binary_search(a, key))

        elif ch == 5:
            a = list(map(int, input("Enter numbers: ").split()))
            clean = list(filter(lambda x: x >= 0, a))
            even = list(filter(lambda x: x % 2 == 0, clean))
            result = list(map(lambda x: x**2, even))
            print("Clean:", clean)
            print("Even:", even)
            print("Squared:", result)

        elif ch == 6:
            print("Total operations:", count)
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input")