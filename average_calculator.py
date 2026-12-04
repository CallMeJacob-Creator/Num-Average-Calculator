print("       Welcome To The Average Calculator")
print(" Input Your Numbers And Type Done When Finished")
print("")
temp = None
counter = 0
total = 0
while temp is None:
    try:
        temp = int(input("Please input your first number: "))
        counter += 1
        total += temp
    except ValueError:
        print("Input Must Be A Number - Try Again")
while temp != "Done" or temp != "done":
    try:
        temp = input("Please enter your next number: ")
        temp = int(temp)
        counter += 1
        total += temp
    except ValueError:
        if temp == "Done" or temp == "done":
            total = total / counter
            print(f"The average is {total}")
            break
        else:
            print("Please enter a valid number")