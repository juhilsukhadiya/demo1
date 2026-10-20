print("welcome to the pattern Generator and Number Analyzer")
print('''select an option:
                    1.Generate a pattern
                    2.Analyze a range of number
                    3.Exit''')

userinput= int(input("enter your choice"))
if(userinput==1):
    pattern1=int(input("enter the number of rows for the patttern"))
    for i in range(5):
        for j in range(i):
            print("*",end="")
        print()

elif(userinput==2):


    startrange=int(input("enter the start of the range:"))
    endrange=int(input("enter the end of the range:"))
    sum=0
    for i in range(startrange,endrange+1):
         sum += i
         if(i%2==0):
             print(f"number {i} is even")
         else:
            print(f"number {i} is odd") 
    print(f"sum of all number from {startrange} to {endrange} is:{sum}")

elif(userinput==3):
    print("Exeting the program .Goodbye")


