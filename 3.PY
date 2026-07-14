def calculate_tax(*salaries):
    try:
        taxes = list(map(lambda salary: salary * 0.10, salaries))
        total_tax = sum(taxes)
        return total_tax

    except TypeError:
        print("Error: Please enter only numeric salary values.")

    except Exception as e:
        print("An error occurred:", e)

total = calculate_tax(30000, 35000, 40000, 45000)
print("Total Tax:", total)