import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

# Bar Chart
avg_salary = df.groupby("department")["salary"].mean()

plt.figure()
plt.bar(avg_salary.index, avg_salary.values)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("average_salary.png")
plt.close()

# Histogram
plt.figure()
plt.hist(df["salary"], bins=5)
plt.title("Salary Distribution")
plt.savefig("salary_histogram.png")
plt.close()

# Scatter Plot
plt.figure()
for dept in df["department"].unique():
    data = df[df["department"] == dept]
    plt.scatter(data["id"], data["salary"], label=dept)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("employee_scatter.png")
plt.close()

# Line Chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure()
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.savefig("monthly_sales.png")
plt.close()

print("All 4 charts created successfully!")