def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            salaries = []
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    name, salary = line.split(",")
                    salaries.append(int(salary))
                except ValueError:
                    print(f"Invalid line skipped: {line}")

        if not salaries:
            return 0, 0

        total = sum(salaries)
        average = total / len(salaries)
        return total, average

    except FileNotFoundError:
        print("File not found.")
        return 0, 0
    
