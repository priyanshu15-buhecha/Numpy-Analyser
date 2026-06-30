from data_analytics import DataAnalytics

print("========== NumPy Analyzer ==========")

rows = int(input("Number of rows: "))
cols = int(input("Number of columns: "))

data = []

print("\nEnter the matrix values")

for i in range(rows):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    data.append(row)

obj = DataAnalytics(data)

while True:

    print("\n====== MENU ======")
    print("1. Display Array")
    print("2. Shape")
    print("3. Sum")
    print("4. Mean")
    print("5. Median")
    print("6. Standard Deviation")
    print("7. Variance")
    print("8. Minimum")
    print("9. Maximum")
    print("10. Percentile")
    print("11. Search")
    print("12. Sort")
    print("13. Filter > Value")
    print("14. Exit")

    choice = int(input("\nEnter choice: "))

    if choice == 1:
        obj.display()

    elif choice == 2:
        print(obj.shape())

    elif choice == 3:
        print(obj.sum())

    elif choice == 4:
        print(obj.mean())

    elif choice == 5:
        print(obj.median())

    elif choice == 6:
        print(obj.std())

    elif choice == 7:
        print(obj.variance())

    elif choice == 8:
        print(obj.minimum())

    elif choice == 9:
        print(obj.maximum())

    elif choice == 10:

        p = int(input("Enter percentile: "))
        print(obj.percentile(p))

    elif choice == 11:

        value = int(input("Enter value to search: "))
        print(obj.search(value))

    elif choice == 12:

        order = input("Ascending (A) or Descending (D): ").upper()

        if order == "D":
            print(obj.sort(True))
        else:
            print(obj.sort())

    elif choice == 13:

        value = int(input("Show values greater than: "))
        print(obj.filter_greater(value))

    elif choice == 14:

        print("Program Ended")
        break

    else:
        print("Invalid Choice")