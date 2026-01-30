import pandas as pd

# Load data
df = pd.read_csv("data/students.csv")

# Add Pass/Fail column
df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 50 else "Fail")

# Group by subject and calculate average marks
avg_scores = df.groupby("subject")["marks"].mean().reset_index()

# Save outputs
df.to_csv("output/cleaned_students.csv", index=False)
avg_scores.to_csv("output/average_scores.csv", index=False)

print("Files saved successfully in output folder.")
