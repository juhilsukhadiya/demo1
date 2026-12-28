import pandas as pd
import matplotlib.pyplot as plt

df = None
fig = None

while True:

    print("\n===== DATA ANALYSIS MENU =====")
    print("1. Load Dataset")
    print("2. Explore Data")
    print("3. DataFrame Operations")
    print("4. Handle Missing Values")
    print("5. Descriptive Statistics")
    print("6. Data Visualization")
    print("7. Save Graph")
    print("8. Exit")

    ch = input("Enter choice: ")

    if ch == "1":

        df = pd.read_csv(r"B:\PythonEx\project\sales_dataset.csv")

        print("Dataset Loaded Successfully!")
        print(df.head())

    elif ch == "2":

        if df is None:
            print("Load Dataset First!")
            continue

        print("\n1. First 5 Rows")
        print("2. Last 5 Rows")
        print("3. Column Names")
        print("4. Data Types")
        print("5. Dataset Info")

        sub = input("Enter choice: ")

        if sub == "1":
            print(df.head())

        elif sub == "2":
            print(df.tail())

        elif sub == "3":
            print(df.columns)

        elif sub == "4":
            print(df.dtypes)

        elif sub == "5":
            df.info()

        else:
            print("Invalid Choice!")

    elif ch == "3":

        if df is None:
            print("Load Dataset First!")
            continue

        print("\n1. Sort Data")
        print("2. Filter Data")
        print("3. Drop Column")

        sub = input("Enter choice: ")

        if sub == "1":

            col = input("Enter column name: ")

            if col in df.columns:
                df = df.sort_values(by=col)
                print(df.head())
            else:
                print("Column Not Found!")

        elif sub == "2":

            col = input("Enter column name: ")
            val = input("Enter value: ")

            if col in df.columns:
                print(df[df[col].astype(str) == val])
            else:
                print("Column Not Found!")

        elif sub == "3":

            col = input("Enter column name: ")

            if col in df.columns:
                df = df.drop(columns=[col])
                print("Column Deleted!")
            else:
                print("Column Not Found!")

        else:
            print("Invalid Choice!")

    elif ch == "4":

        if df is None:
            print("Load Dataset First!")
            continue

        print("\n1. Show Missing Values")
        print("2. Fill Missing Values with Mean")
        print("3. Drop Missing Rows")
        print("4. Replace Missing Values")

        sub = input("Enter choice: ")

        if sub == "1":
            print(df.isnull().sum())

        elif sub == "2":
            df = df.fillna(df.mean(numeric_only=True))
            print("Missing Values Filled!")

        elif sub == "3":
            df = df.dropna()
            print("Missing Rows Deleted!")

        elif sub == "4":
            val = input("Enter replacement value: ")
            df = df.fillna(val)
            print("Values Replaced!")

        else:
            print("Invalid Choice!")

    elif ch == "5":

        if df is None:
            print("Load Dataset First!")
            continue

        print(df.describe())

    elif ch == "6":

        if df is None:
            print("Load Dataset First!")
            continue

        print("\n1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")

        sub = input("Enter choice: ")

        fig, ax = plt.subplots()

        if sub == "1":

            x = input("Enter X column: ")
            y = input("Enter Y column: ")

            if x in df.columns and y in df.columns:
                ax.bar(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)

        elif sub == "2":

            x = input("Enter X column: ")
            y = input("Enter Y column: ")

            if x in df.columns and y in df.columns:
                ax.plot(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)

        elif sub == "3":

            x = input("Enter X column: ")
            y = input("Enter Y column: ")

            if x in df.columns and y in df.columns:
                ax.scatter(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)

        elif sub == "4":

            x = input("Enter Labels column: ")
            y = input("Enter Values column: ")

            if x in df.columns and y in df.columns:
                ax.pie(df[y], labels=df[x], autopct="%1.1f%%")

        elif sub == "5":

            col = input("Enter column name: ")

            if col in df.columns:
                ax.hist(df[col].dropna(), bins=10)
                ax.set_xlabel(col)

        elif sub == "6":

            x = input("Enter X column: ")
            cols = input("Enter Y columns separated by comma: ")
            cols = cols.split(",")

            if x in df.columns and all(c.strip() in df.columns for c in cols):
                cols = [c.strip() for c in cols]
                ax.stackplot(df[x], *[df[c] for c in cols])
                ax.legend(cols)

        else:
            plt.close(fig)
            fig = None
            print("Invalid Choice!")
            continue

        plt.tight_layout()
        plt.show()

    elif ch == "7":

        if fig is None:
            print("Create Graph First!")

        else:
            name = input("Enter file name (example: graph.png): ")
            fig.savefig(name)
            print("Graph Saved Successfully!")

    elif ch == "8":

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")