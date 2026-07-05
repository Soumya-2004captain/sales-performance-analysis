import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Display basic information
print("First 5 Rows")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Attrition Count
plt.figure(figsize=(6,4))
df['Attrition'].value_counts().plot(kind='bar')
plt.title("Employee Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Employees")
plt.show()

# Department Distribution
plt.figure(figsize=(6,4))
df['Department'].value_counts().plot(kind='bar')
plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Employees")
plt.show()

# Job Role Distribution
plt.figure(figsize=(8,5))
df['JobRole'].value_counts().plot(kind='bar')
plt.title("Employees by Job Role")
plt.xticks(rotation=45)
plt.show()

# Overtime vs Attrition
pd.crosstab(df['OverTime'], df['Attrition']).plot(kind='bar')
plt.title("OverTime vs Attrition")
plt.show()

# Monthly Income Distribution
plt.figure(figsize=(7,4))
plt.hist(df['MonthlyIncome'], bins=20)
plt.title("Monthly Income Distribution")
plt.xlabel("Monthly Income")
plt.ylabel("Frequency")
plt.show()

print("\nAnalysis Completed Successfully.")