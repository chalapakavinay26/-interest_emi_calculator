def calculate_simple_interest(principal, annual_rate, years):
    interest = (principal * annual_rate * years) / 100
    total_amount = principal + interest
    return interest, total_amount


def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / (12 * 100)
    if monthly_rate == 0:
        emi = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        emi = (principal * monthly_rate * factor) / (factor - 1)

    total_payment = emi * months
    total_interest = total_payment - principal
    return emi, total_interest, total_payment


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Value must be greater than 0. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Value must be greater than 0. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def show_menu():
    print("\n=== Simple Interest and EMI Calculator ===")
    print("1. Calculate Simple Interest")
    print("2. Calculate Loan EMI")
    print("3. Exit")


def run_calculator():
    while True:
        show_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            principal = get_positive_float("Enter principal amount: ")
            rate = get_non_negative_float("Enter annual interest rate (%): ")
            years = get_positive_float("Enter time period (in years): ")

            interest, total_amount = calculate_simple_interest(principal, rate, years)
            print("\n--- Simple Interest Summary ---")
            print(f"Principal Amount : {principal:.2f}")
            print(f"Annual Rate      : {rate:.2f}%")
            print(f"Time Period      : {years:.2f} years")
            print(f"Simple Interest  : {interest:.2f}")
            print(f"Total Amount     : {total_amount:.2f}")

        elif choice == "2":
            principal = get_positive_float("Enter loan principal amount: ")
            annual_rate = get_non_negative_float("Enter annual interest rate (%): ")
            months = get_positive_int("Enter loan tenure (in months): ")

            emi, total_interest, total_payment = calculate_emi(principal, annual_rate, months)
            print("\n--- Loan EMI Summary ---")
            print(f"Loan Principal   : {principal:.2f}")
            print(f"Annual Rate      : {annual_rate:.2f}%")
            print(f"Tenure           : {months} months")
            print(f"Monthly EMI      : {emi:.2f}")
            print(f"Total Interest   : {total_interest:.2f}")
            print(f"Total Payment    : {total_payment:.2f}")

        elif choice == "3":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    run_calculator()
