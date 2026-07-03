import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("US_Accidents_March23.csv")

print("Dataset Shape:", df.shape)
print(df.head())

# Convert Start_Time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'])

# Extract hour
df['Hour'] = df['Start_Time'].dt.hour

# Graph 1: Accidents by Hour
plt.figure(figsize=(8,5))
sns.countplot(x='Hour', data=df)
plt.title("Accidents by Hour")
plt.show()

# Graph 2: Severity Distribution
plt.figure(figsize=(6,4))
sns.countplot(x='Severity', data=df)
plt.title("Severity Distribution")
plt.show()

# Graph 3: Weather Conditions
plt.figure(figsize=(8,5))
df['Weather_Condition'].value_counts().plot(kind='bar')
plt.title("Weather Conditions")
plt.show()

print("Task 5 Completed Successfully!")