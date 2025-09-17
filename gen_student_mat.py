import pandas as pd
import numpy as np

# Number of synthetic rows
num_rows = 15

# Possible categorical values (mirroring UCI dataset)
schools = ["GP", "MS"]
sexes = ["F", "M"]
addresses = ["U", "R"]
famsizes = ["LE3", "GT3"]
pstatuses = ["T", "A"]
jobs = ["teacher", "health", "services", "at_home", "other"]
reasons = ["home", "reputation", "course", "other"]
guardians = ["mother", "father", "other"]
yesno = ["yes", "no"]

# Generate synthetic data
data = {
    "school": np.random.choice(schools, num_rows),
    "sex": np.random.choice(sexes, num_rows),
    "age": np.random.randint(15, 22, num_rows),
    "address": np.random.choice(addresses, num_rows),
    "famsize": np.random.choice(famsizes, num_rows),
    "Pstatus": np.random.choice(pstatuses, num_rows),
    "Medu": np.random.randint(0, 5, num_rows),
    "Fedu": np.random.randint(0, 5, num_rows),
    "Mjob": np.random.choice(jobs, num_rows),
    "Fjob": np.random.choice(jobs, num_rows),
    "reason": np.random.choice(reasons, num_rows),
    "guardian": np.random.choice(guardians, num_rows),
    "traveltime": np.random.randint(1, 5, num_rows),
    "studytime": np.random.randint(1, 5, num_rows),
    "failures": np.random.randint(0, 4, num_rows),
    "schoolsup": np.random.choice(yesno, num_rows),
    "famsup": np.random.choice(yesno, num_rows),
    "paid": np.random.choice(yesno, num_rows),
    "activities": np.random.choice(yesno, num_rows),
    "nursery": np.random.choice(yesno, num_rows),
    "higher": np.random.choice(yesno, num_rows),
    "internet": np.random.choice(yesno, num_rows),
    "romantic": np.random.choice(yesno, num_rows),
    "famrel": np.random.randint(1, 6, num_rows),
    "freetime": np.random.randint(1, 6, num_rows),
    "goout": np.random.randint(1, 6, num_rows),
    "Dalc": np.random.randint(1, 6, num_rows),
    "Walc": np.random.randint(1, 6, num_rows),
    "health": np.random.randint(1, 6, num_rows),
    "absences": np.random.randint(0, 30, num_rows),
    "G1": np.random.randint(0, 21, num_rows),
    "G2": np.random.randint(0, 21, num_rows),
    "G3": np.random.randint(0, 21, num_rows),
}

# Create DataFrame
df = pd.DataFrame(data)

# Save as semicolon-separated CSV (like UCI original)
df.to_csv("student-mat.csv", sep=";", index=False)

print("✅ Synthetic student-mat.csv generated with", num_rows, "rows.")
