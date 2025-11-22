from queries import top_5_products, monthly_revenue, out_of_stock

def main():
    while True:
        print("\n---- Sales Analytics Menu ----")
        print("1. Top 5 Selling Products")
        print("2. Monthly Revenue")
        print("3. Low Stock Products")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("\nTop 5 Products:")
            for name, total in top_5_products():
                print(f"{name}: {total} units")
        elif choice == "2":
            print("\nMonthly Revenue:")
            for month, rev in monthly_revenue():
                print(f"{month}: ₹{int(rev)}")
        elif choice == "3":
            print("\nLow Stock Products:")
            for name, stock in out_of_stock():
                print(f"{name}: {stock} left")
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()