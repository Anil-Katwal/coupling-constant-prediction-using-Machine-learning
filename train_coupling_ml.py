import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('final_preprocessing.csv')

# Features and target
X = df[['X', 'Y', 'Z', 'Distance', 'Angle']].astype(float)
y = df['Coupling'].astype(float)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define models with pipelines (scaling included)
models = {
    'LinearRegression': make_pipeline(StandardScaler(), LinearRegression()),
    'Ridge': make_pipeline(StandardScaler(), Ridge()),
    'RandomForest': make_pipeline(StandardScaler(), RandomForestRegressor(n_estimators=100, random_state=42)),
    'GradientBoosting': make_pipeline(StandardScaler(), GradientBoostingRegressor(n_estimators=100, random_state=42)),
    'SVR': make_pipeline(StandardScaler(), SVR())
}

# Evaluate models
results = []
print("Model Performance (5-fold CV):")
for name, model in models.items():
    rmse_scores = -cross_val_score(model, X_train, y_train, cv=5, scoring='neg_root_mean_squared_error')
    r2_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
    results.append({
        'Model': name,
        'CV_RMSE': rmse_scores.mean(),
        'CV_R2': r2_scores.mean()
    })
    print(f"{name}: CV RMSE = {rmse_scores.mean():.6f}, CV R2 = {r2_scores.mean():.4f}")

# Save summary table
results_df = pd.DataFrame(results)
results_df.to_csv('model_performance_summary.csv', index=False)

# Highlight models with >90% accuracy (R2 > 0.90)
print("\nModels with CV R2 > 0.90:")
print(results_df[results_df['CV_R2'] > 0.90])

# Train and test the best model (highest CV R2)
best_model_name = results_df.sort_values('CV_R2', ascending=False).iloc[0]['Model']
best_model = models[best_model_name]
best_model.fit(X_train, y_train)
y_pred = best_model.predict(X_test)

print(f"\nBest model: {best_model_name}")
print(f"Test RMSE: {mean_squared_error(y_test, y_pred, squared=False):.6f}")
print(f"Test R2: {r2_score(y_test, y_pred):.4f}")

# Plot predicted vs actual (scatter plot)
plt.figure(figsize=(6,6))
plt.scatter(y_test, y_pred, alpha=0.8)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Coupling')
plt.ylabel('Predicted Coupling')
plt.title(f'Predicted vs Actual Coupling ({best_model_name})')
plt.tight_layout()
plt.savefig('pred_vs_actual.png', dpi=300)
plt.show()

# Confusion matrix-like plot for regression (2D histogram)
plt.figure(figsize=(6,6))
plt.hist2d(y_test, y_pred, bins=50, cmap='Blues')
plt.colorbar(label='Counts')
plt.xlabel('Actual Coupling')
plt.ylabel('Predicted Coupling')
plt.title(f'2D Histogram: Actual vs Predicted ({best_model_name})')
plt.tight_layout()
plt.savefig('confusion_matrix_regression.png', dpi=300)
plt.show() 