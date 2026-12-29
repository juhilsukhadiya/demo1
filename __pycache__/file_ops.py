def create_file(filename):
    f = open(filename, "w")
    f.close()
    print("File Created Successfully!")


def write_file(filename, data):
    f = open(filename, "w")
    f.write(data)
    f.close()
    print("Data Written Successfully!")


def read_file(filename):
    try:
        f = open(filename, "r")
        print("File Content:")
        print(f.read())
        f.close()

    except FileNotFoundError:
        print("File Not Found!")


def append_file(filename, data):
    f = open(filename, "a")
    f.write("\n" + data)
    f.close()
    print("Data Appended Successfully!")