import numpy as np

arr = None

print("Welcome to NumPy Analyzer")
print("------------------------------")

while True:
    print("\n1. Create Array")
    print("2. Math Operations")
    print("3. Combine and Split")
    print("4. Search, Sort and Filter")
    print("5. Statistics")
    print("6. Exit")

    ch = input("Enter your choice: ")

    
    if ch == "1":
        print("\n1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        t = input("Enter array type: ")

        if t == "1":
            n = int(input("Enter size: "))
            values = list(map(int, input("Enter values: ").split()))
            arr = np.array(values).reshape(n)

        elif t == "2":
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))
            values = list(map(int, input("Enter values: ").split()))
            arr = np.array(values).reshape(r, c)

        elif t == "3":
            d = int(input("Enter depth: "))
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))
            values = list(map(int, input("Enter values: ").split()))
            arr = np.array(values).reshape(d, r, c)

        else:
            print("Invalid array type")
            continue

        print("Array:\n", arr)

        
        print("\n1. Indexing")
        print("2. Slicing")
        print("3. Back")

        op = input("Enter choice: ")

        if op == "1":
            index = int(input("Enter index: "))
            print("Element:", arr.flat[index])

        elif op == "2":
            start = int(input("Enter start: "))
            end = int(input("Enter end: "))
            print("Sliced Array:\n", arr.flat[start:end])

    
    elif ch == "6":
        print("Thank you! Goodbye.")
        break

    
    elif arr is None:
        print("Please create an array first.")

    
    elif ch == "2":
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = input("Enter choice: ")

        values = list(map(int, input("Enter second array values: ").split()))
        arr2 = np.array(values).reshape(arr.shape)

        if op == "1":
            print("Result:\n", arr + arr2)

        elif op == "2":
            print("Result:\n", arr - arr2)

        elif op == "3":
            print("Result:\n", arr * arr2)

        elif op == "4":
            print("Result:\n", arr / arr2)

        else:
            print("Invalid choice")

    
    elif ch == "3":
        print("\n1. Combine")
        print("2. Split")

        op = input("Enter choice: ")

        if op == "1":
            values = list(map(int, input("Enter second array: ").split()))
            arr2 = np.array(values).reshape(arr.shape)

            print("Combined Array:\n", np.concatenate((arr, arr2)))

        elif op == "2":
            n = int(input("Enter number of parts: "))
            result = np.array_split(arr, n)

            for part in result:
                print(part)

    
    elif ch == "4":
        print("\n1. Search")
        print("2. Sort")
        print("3. Filter")

        op = input("Enter choice: ")

        if op == "1":
            value = int(input("Enter value: "))
            print("Index:", np.where(arr == value))

        elif op == "2":
            print("Sorted Array:\n", np.sort(arr))

        elif op == "3":
            value = int(input("Enter value: "))
            print("Filtered Array:", arr[arr > value])

    
    elif ch == "5":
        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")

        op = input("Enter choice: ")

        if op == "1":
            print("Sum:", np.sum(arr))

        elif op == "2":
            print("Mean:", np.mean(arr))

        elif op == "3":
            print("Median:", np.median(arr))

        elif op == "4":
            print("Standard Deviation:", np.std(arr))

        elif op == "5":
            print("Variance:", np.var(arr))

        else:
            print("Invalid choice")

    else:
        print("Invalid choice. Try again.")