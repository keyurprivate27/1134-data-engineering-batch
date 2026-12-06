import csv
import os

input_file = "/home/azureuser/etl-project/input/employee.csv"
output_file = "/home/azureuser/etl-project/output/processed_employees.csv"

os.makedirs("output", exist_ok=True)

# EXTRACT: Read the source CSV
with open(input_file, "r", newline="") as source:
    reader = csv.DictReader(source)

    # TRANSFORM and LOAD: Write enriched records to a new CSV
    fields = [
        "id",
        "name",
        "department",
        "salary",
        "bonus",
        "total_salary"
    ]

    with open(output_file, "w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()

        for row in reader:
            salary = int(row["Salary"])
            bonus = round(salary * 0.10, 2)
            total_salary = round(salary + bonus, 2)

            writer.writerow({
                "id": row["EmpId"],
                "name": row["Name"],
                "department": row["Department"],
                "salary": salary,
                "bonus": bonus,
                "total_salary": total_salary
            })

print("Transformation completed successfully.")
print(f"Output created: {output_file}")
