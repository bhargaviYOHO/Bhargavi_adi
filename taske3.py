'''import numpy as np
marks = np.array([[70, 80, 90],[60, 75, 85],[88, 92, 79],[55, 65, 70]])
print("Shape:", marks.shape)  # (4, 3) -> 4 rows (students), 3 columns (subjects)
print("Dtype:", marks.dtype)  # Data type of elements (e.g., int64 or int32)
print("Size:", marks.size)  # Total number of elements (4 * 3 = 12)

# 2. Slice the first two students (rows 0 and 1) and the last subject (column -1)
first_two_students = marks[:2]
last_subject = marks[:, -1]

print("\nFirst two students:\n", first_two_students)
print("Last subject marks:", last_subject)
# 3. Compute each student's average (across columns -> axis=1)
# and each subject's average (across rows -> axis=0)
student_averages = np.mean(marks, axis=1)
subject_averages = np.mean(marks, axis=0)

print("\nStudent averages:", np.round(student_averages, 2))
print("Subject averages:", np.round(subject_averages, 2))

# 4. Use broadcasting to add 5 grace marks to every value
grace_marks = marks + 5
print("\nMarks with 5 grace marks:\n", grace_marks)
# 5. Use np.dot (or @) with weights [0.3, 0.3, 0.4] for weighted scores
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = marks @ weights  # equivalent to np.dot(marks, weights)

print("\nWeighted scores:", weighted_scores)

# Reshape np.arange(12) into a 3x4 array
arr_12 = np.arange(12)
reshaped_3x4 = arr_12.reshape(3, 4)

print("\nReshaped 3x4 array:\n", reshaped_3x4) '''

'''import numpy as np
import pandas as pd

# 1. Create employees.csv and load it with pd.read_csv
csv_data = """id,name,department,salary,city
1,Arun,Sales,30000,Chennai
2,Priya,HR,45000,Chennai
3,Rahul,IT,60000,Bangalore
4,Divya,IT,75000,Chennai
5,Karthik,Finance,90000,Mumbai
6,Meena,Sales,52000,Bangalore
7,Suresh,IT,68000,Chennai
8,Anitha,HR,48000,Mumbai"""

with open("employees.csv", "w") as f:
  f.write(csv_data)

df = pd.read_csv("employees.csv")

# 2. Inspect with head(), info(), and describe()
print("--- df.head() ---")
print(df.head())

print("\n--- df.info() ---")
df.info()

print("\n--- df.describe() ---")
print(df.describe())

# 3. Select the 'name' column, then 'name' and 'salary' together
print("\n--- Name column ---")
print(df["name"])

print("\n--- Name and salary columns ---")
print(df[["name", "salary"]])

# 4. Use df.loc[] for Chennai employee names and df.iloc[0:3, 1:3] for positional slicing
chennai_names = df.loc[df["city"] == "Chennai", "name"]
print("\nChennai:", ", ".join(chennai_names))

print("\n--- df.iloc[0:3, 1:3] slice ---")
print(df.iloc[0:3, 1:3])

# 5. Filter employees with salary > 50000 and IT department employees, then print counts
high_salary_df = df[df["salary"] > 50000]
it_df = df[df["department"] == "IT"]

print(f"\nSalary above 50000: {len(high_salary_df)} employees")
print("IT department:", ", ".join(it_df["name"]), f"(Count: {len(it_df)})")

# Bonus Challenge: Reshape 24 values into 2x3x4 and print shape of each slice along axis 0
arr_24 = np.arange(24)
arr_3d = arr_24.reshape(2, 3, 4)

print("\n--- Bonus Challenge: Slices along axis 0 ---")
for i in range(arr_3d.shape[0]):
  print(f"Slice {i} shape:", arr_3d[i].shape)'''

'''import pandas as pd

# 1. Create orders.csv and load it
csv_data = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900"""

with open("orders.csv", "w", encoding="utf-8") as f:
  f.write(csv_data)

df = pd.read_csv("orders.csv")

# 2. Find missing values and duplicate rows
missing_amount = df["amount"].isna().sum()
duplicate_count = df.duplicated().sum()
print(f"Missing: amount {missing_amount} | Duplicates: {duplicate_count}")

# 3. Remove the duplicate row and fill the missing amount with the median
df = df.drop_duplicates()

# Ensure amount is numeric before calculating the median
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
median_val = df["amount"].median()
print(f"Median used: {median_val}")

df["amount"] = df["amount"].fillna(median_val)

# 4. Ensure amount is numeric and order_id is a string
df["amount"] = df["amount"].astype(float)  # or int64 once no NaNs remain
df["order_id"] = df["order_id"].astype(str)

# 5. Group by customer_id and aggregate total amount and order count
summary = df.groupby("customer_id").agg(
    total=("amount", "sum"), orders=("order_id", "count")
)

print(summary)'''


import pandas as pd

# --- Step 0: Recreate cleaned orders DataFrame from Task 1 ---
orders_csv = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900"""

with open("orders.csv", "w", encoding="utf-8") as f:
  f.write(orders_csv)

orders_df = pd.read_csv("orders.csv").drop_duplicates()
orders_df["amount"] = pd.to_numeric(orders_df["amount"], errors="coerce")
orders_df["amount"] = orders_df["amount"].fillna(orders_df["amount"].median())
orders_df["amount"] = orders_df["amount"].astype(float)
orders_df["order_id"] = orders_df["order_id"].astype(str)

# --- 1. Create customers.csv and load it ---
customers_csv = """customer_id,name,city
101,Arun,Chennai
102,Priya,Mumbai
103,Rahul,Chennai
105,Divya,Bangalore"""

with open("customers.csv", "w", encoding="utf-8") as f:
  f.write(customers_csv)

customers_df = pd.read_csv("customers.csv")

# --- 2. Inner join on customer_id ---
inner_df = pd.merge(orders_df, customers_df, on="customer_id", how="inner")
print(
    f"Inner join rows: {len(inner_df)} (customer 104 dropped, customer 105"
    " unmatched)"
)
print(inner_df)

# --- 3. Left join from customers and list customers with no orders ---
left_df = pd.merge(customers_df, orders_df, on="customer_id", how="left")
no_orders = left_df[left_df["order_id"].isna()]["name"].tolist()
print("\nLeft join rows:")
print(left_df)
print("No orders:", ", ".join(no_orders))

# --- 4. Outer join and find the order that has no customer record ---
outer_df = pd.merge(orders_df, customers_df, on="customer_id", how="outer")
unmatched_orders = outer_df[outer_df["name"].isna()]["customer_id"].tolist()
print("\nOuter join rows:")
print(outer_df)
print(
    "Order without customer: customer_id",
    ", ".join(str(cid) for cid in unmatched_orders),
)

# --- Bonus Challenge: pd.concat two monthly order files + groupby ---
month1_csv = """order_id,customer_id,amount
1,101,500
2,102,600
4,103,300"""

month2_csv = """order_id,customer_id,amount
3,101,700
5,104,900
6,105,400"""

with open("orders_month1.csv", "w", encoding="utf-8") as f:
  f.write(month1_csv)

with open("orders_month2.csv", "w", encoding="utf-8") as f:
  f.write(month2_csv)

m1_df = pd.read_csv("orders_month1.csv")
m2_df = pd.read_csv("orders_month2.csv")

combined_orders = pd.concat([m1_df, m2_df], ignore_index=True)
combined_orders["order_id"] = combined_orders["order_id"].astype(str)

monthly_summary = combined_orders.groupby("customer_id").agg(
    total=("amount", "sum"), orders=("order_id", "count")
)
print("\n--- Bonus Challenge: Combined Monthly Orders Summary ---")
print(monthly_summary)