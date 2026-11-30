import matplotlib.pyplot as plt
import pandas as pd

# Load Day 3 dataset
df = pd.read_csv("employees.csv")

# Clean whitespace in headers and ensure salary is numeric
df.columns = df.columns.str.strip()
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df = df.dropna(subset=["department", "salary"])

# ---------------------------------------------------------
# 1. Bar chart: Average salary per department
# ---------------------------------------------------------
dept_avg = df.groupby("department", as_index=False)["salary"].mean()

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(dept_avg["department"], dept_avg["salary"], color="#2b6cb0")

ax.set_title("Average Salary per Department", fontsize=14, fontweight="bold")
ax.set_xlabel("Department", fontsize=11)
ax.set_ylabel("Average Salary", fontsize=11)
ax.bar_label(bars, fmt="%.2f", padding=4, fontsize=9)
ax.set_ylim(0, dept_avg["salary"].max() * 1.15)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("avg_salary_by_department.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------
# 2. Histogram: Salary distribution with 5 bins
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["salary"], bins=5, color="#2c7a7b", edgecolor="black", alpha=0.85)

ax.set_title("Salary Distribution (5 Bins)", fontsize=14, fontweight="bold")
ax.set_xlabel("Salary", fontsize=11)
ax.set_ylabel("Employee Count", fontsize=11)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("salary_histogram.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------
# 3. Scatter plot: id vs salary coloured by department
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 5))

for dept, group in df.groupby("department"):
    ax.scatter(
        group["id"],
        group["salary"],
        label=dept,
        s=65,
        alpha=0.85,
    )

ax.set_title("Employee ID vs. Salary by Department", fontsize=14, fontweight="bold")
ax.set_xlabel("Employee ID", fontsize=11)
ax.set_ylabel("Salary", fontsize=11)
ax.legend(title="Department")
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig("id_vs_salary_scatter.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------
# 4. Line chart: Monthly sales (Jan to Jun) with markers
# ---------------------------------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(
    months,
    sales,
    marker="o",
    linestyle="-",
    linewidth=2,
    markersize=7,
    color="#c05621",
)

for month, value in zip(months, sales):
    ax.annotate(
        str(value),
        (month, value),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center",
        fontsize=9,
    )

ax.set_title("Monthly Sales (Jan - Jun)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Sales", fontsize=11)
ax.set_ylim(min(sales) - 3, max(sales) + 4)
ax.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("monthly_sales_line.png", dpi=300)
plt.close(fig)

print("Generated all 4 PNG charts successfully.")


