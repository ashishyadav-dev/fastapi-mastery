import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Set seed for reproducibility
np.random.seed(42)

n_samples = 2500

# 1. College Tier (1: Tier-1, 2: Tier-2, 3: Tier-3)
# Tier 1 = ~20%, Tier 2 = ~35%, Tier 3 = ~45%
college_tier = np.random.choice([1, 2, 3], size=n_samples, p=[0.20, 0.35, 0.45])

# 2. CGPA (between 5.0 and 10.0)
cgpa = np.random.uniform(5.5, 9.8, n_samples)

# 3. Internships (0 to 3)
internships = np.random.choice([0, 1, 2, 3], size=n_samples, p=[0.35, 0.35, 0.20, 0.10])

# 4. Projects (1 to 5)
projects = np.random.randint(1, 6, n_samples)

# 5. Coding / DSA Assessment Score (30 to 100)
coding_score = np.random.uniform(35, 100, n_samples)

# 6. Communication Score (40 to 100)
communication_score = np.random.uniform(40, 100, n_samples)

# 7. Backlogs (0, 1, 2, 3) - 0 is most common
backlogs = np.random.choice([0, 1, 2, 3], size=n_samples, p=[0.75, 0.15, 0.07, 0.03])

# Calculate placement score with realistic weightage:
# - Tier-1 gives big boost (+25), Tier-2 (+12), Tier-3 (0)
# - Backlogs severely penalize (-30 per backlog)
# - Coding score & CGPA have high impact
tier_boost = np.where(college_tier == 1, 25, np.where(college_tier == 2, 12, 0))
backlog_penalty = backlogs * 30

placement_score = (
    tier_boost +
    (cgpa * 9) +
    (internships * 7) +
    (projects * 4) +
    (coding_score * 0.4) +
    (communication_score * 0.25) -
    backlog_penalty +
    np.random.normal(0, 7, n_samples)
)

# Threshold for placement (1: Placed, 0: Not Placed)
placed = (placement_score > 115).astype(int)

# Create DataFrame
df = pd.DataFrame({
    'college_tier': college_tier,
    'cgpa': np.round(cgpa, 2),
    'internships': internships,
    'projects': projects,
    'coding_score': np.round(coding_score, 1),
    'communication_score': np.round(communication_score, 1),
    'backlogs': backlogs,
    'placed': placed
})

# Features and Target
feature_cols = [
    'college_tier',
    'cgpa',
    'internships',
    'projects',
    'coding_score',
    'communication_score',
    'backlogs'
]

X = df[feature_cols]
y = df['placed']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=150, max_depth=10, random_state=42)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"Updated Model Trained! Accuracy: {accuracy * 100:.2f}%")

# Save model dictionary with feature names & metadata for easy loading in FastAPI
model_payload = {
    'model': model,
    'feature_names': feature_cols
}

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Saved model as model.pkl")
