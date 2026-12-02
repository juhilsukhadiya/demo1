data = []
total_count = 0



def input_data():
    """Accept data from user."""
    global data

    values = input("Enter numbers separated by spaces: ")
    data = []

    for value in values.split():
        data.append(int(value))

    print("Data has been stored successfully!")



def display_summary():
    """Display basic statistics."""

    if len(data) == 0:
        print("Please enter data first!")
        return

    print("\nData Summary:")
    print("Total elements:", len(data))
    print("Minimum value:", min(data))
    print("Maximum value:", max(data))
    print("Sum of all values:", sum(data))
    print("Average value:", round(sum(data) / len(data), 2))



def factorial(n):
    """Calculate factorial using recursion."""

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def calculate_factorial():
    n = int(input("Enter a number: "))

    if n < 0:
        print("Enter a non-negative number!")
    else:
        print("Factorial of", n, "is:", factorial(n))



def filter_data():
    """Filter values using lambda function."""

    if len(data) == 0:
        print("Please enter data first!")
        return

    threshold = int(input("Enter threshold value: "))

    result = list(filter(lambda x: x >= threshold, data))

    print("Filtered Data:", result)



def sort_data():
    """Sort data in ascending or descending order."""

    if len(data) == 0:
        print("Please enter data first!")
        return

    print("1. Ascending")
    print("2. Descending")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data.sort()
        print("Sorted Data in Ascending Order:")
        print(data)

    elif choice == 2:
        data.sort(reverse=True)
        print("Sorted Data in Descending Order:")
        print(data)

    else:
        print("Invalid choice!")



def statistics():
    """Return multiple dataset statistics."""

    global total_count

    total_count = len(data)

    minimum = min(data)
    maximum = max(data)
    total = sum(data)
    average = total / total_count

    return minimum, maximum, total, round(average, 2)


def display_statistics():
    if len(data) == 0:
        print("Please enter data first!")
        return

    minimum, maximum, total, average = statistics()

    print("\nDataset Statistics:")
    print("Minimum value:", minimum)
    print("Maximum value:", maximum)
    print("Sum of all values:", total)
    print("Average value:", average)



def show_details(*args, **kwargs):
    """Demonstrate args and kwargs."""

    print("Values:", args)

    for key, value in kwargs.items():
        print(key, ":", value)



while True:

    print("\n================================")
    print(" DATA ANALYZER AND TRANSFORMER")
    print("================================")

    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

    choice = int(input("\nPlease enter your choice: "))

    if choice == 1:
        input_data()

    elif choice == 2:
        display_summary()

    elif choice == 3:
        calculate_factorial()

    elif choice == 4:
        filter_data()

    elif choice == 5:
        sort_data()

    elif choice == 6:
        display_statistics()

    elif choice == 7:
        print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")