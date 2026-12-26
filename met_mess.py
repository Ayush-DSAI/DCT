import pandas as pd
import numpy as np

# Load original clean data
df = pd.read_csv(r"C:\Users\ayush\Desktop\Python\data\Meteorite_Landings.csv")

# --- SABOTAGE PHASE 1: DUPLICATES (Unit II, Slide 263) ---
# The original data has 0 duplicates. Let's add 500 exact duplicates.
duplicates = df.sample(n=500, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# --- SABOTAGE PHASE 2: INCONSISTENCY (Unit II, Slide 8) ---
# Slide 8 mentions "Uniform format". Let's break that.
# We'll randomly uppercase/lowercase the 'recclass' column (e.g., "L5", "l5", "L5 ")
# This forces you to use string manipulation (.str.strip().str.upper())
random_idx = df.sample(frac=0.1, random_state=42).index
df.loc[random_idx, 'recclass'] = df.loc[random_idx, 'recclass'].str.lower()
random_idx_space = df.sample(frac=0.1, random_state=99).index
df.loc[random_idx_space, 'recclass'] = df.loc[random_idx_space, 'recclass'] + " "

# --- SABOTAGE PHASE 3: REDUNDANCY (Unit II, Slide 261-267) ---
# Slide 267 says "Remove redundant attributes".
# We'll add a 'mass_lbs' column that is perfectly correlated with 'mass (g)'.
# You must detect this using a Correlation Matrix (Slide 265) and drop one.
df['mass_lbs'] = df['mass (g)'] * 0.00220462

# --- SABOTAGE PHASE 4: NOISY DATA (Unit II, Slide 7) ---
# Slide 7 mentions "Accuracy". Let's corrupt some geolocation data.
# We'll set some Latitudes to impossible values (e.g., 150 degrees).
# You must detect this using validity checks (Lat must be between -90 and 90).
bad_lat_idx = df.sample(n=100, random_state=42).index
df.loc[bad_lat_idx, 'reclat'] = 150

# --- SABOTAGE PHASE 5: MNAR MISSINGNESS (Unit II, Slide 17) ---
# Create a "Missing Not At Random" pattern.
# Let's delete 'mass (g)' values, but ONLY for the heaviest meteorites.
# This makes simple mean imputation dangerous (it will underestimate the true mean).
heavy_indices = df[df['mass (g)'] > 10000].index
drop_indices = np.random.choice(heavy_indices, size=int(len(heavy_indices)*0.3), replace=False)
df.loc[drop_indices, 'mass (g)'] = np.nan

# Save the messy file
df.to_csv(r"C:\Users\ayush\Desktop\Python\data\Meteorite_Landings_Messy.csv", index=False)
print("Dataset successfully ruined! Good luck fixing it.")