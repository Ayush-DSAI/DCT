import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
# Use 'r' to handle path issues easily

df = pd.read_csv(r"C:\Users\ayush\Desktop\Python\data\Meteorite_Landings.csv")

print("STEP 1: PREVIEW DATA (HEAD)")
print(df.head())


print("STEP 2: DATA STRUCTURE (INFO)")
print(df.info())


print("STEP 3: STATISTICAL SUMMARY (DESCRIBE)")
# .T transposes the table to make it easier to read
print(df.describe().T)


print("STEP 4: CHECK MISSING VALUES")
print(df.isnull().sum())


print("STEP 5: CHECK FOR WEIRD YEARS (OUTLIERS)")
max_year = df['year'].max()
min_year = df['year'].min()
print(f"Oldest Meteorite Year: {min_year}")
print(f"Newest Meteorite Year: {max_year}")
if max_year > 2026:
    print("WARNING: Dataset contains future years (Data Error)!")

# Setup Grid
plt.figure(figsize=(15, 10))

# 1. Mass Distribution (Log Scale)
plt.subplot(2, 2, 1)
plt.hist(df['mass (g)'].dropna(), bins=50, log=True, color='skyblue', edgecolor='black')
plt.title('Distribution of Meteorite Masses (Log Scale)')
plt.xlabel('Mass (g)')
plt.ylabel('Frequency (Log)')

# 2. Top 10 Classes
plt.subplot(2, 2, 2)
df['recclass'].value_counts().head(10).plot(kind='bar', color='salmon', edgecolor='black')
plt.title('Top 10 Meteorite Classes')

# 3. Year of Discovery
plt.subplot(2, 2, 3)
# Filter strictly valid years to hide the "2101" error
valid_years = df[(df['year'] >= 800) & (df['year'] <= 2024)]['year']
plt.hist(valid_years, bins=50, color='lightgreen', edgecolor='black')
plt.title('Meteorite Discoveries by Year')

# 4. Fall vs Found
plt.subplot(2, 2, 4)
df['fall'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['gold', 'lightcoral'])
plt.title('Fall vs. Found')

plt.tight_layout()
plt.show()