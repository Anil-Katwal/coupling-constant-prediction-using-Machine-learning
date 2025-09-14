# Coupling Constant Prediction Using Machine Learning

This repository contains code and data for predicting **NMR coupling constants** using machine learning models. The project explores different regression and classification techniques to evaluate their performance in capturing the relationship between molecular geometry and coupling constants.  

## Models Implemented
- **Logistic Regression**  
- **Lasso Regression**  
- **Random Forest Classifier**  
- **XGBoost Classifier**  

Among the models tested, **XGBoost achieved the highest accuracy** in predicting coupling constants, demonstrating its effectiveness in handling complex, non-linear relationships in the dataset.  

## Repository Structure
- `clean.py` – Preprocessing and cleaning of the dataset  
- `generate_batch_final.py` – Script for generating training batches  
- `train_coupling_ml.py` – Training script for different ML models  
- `coup-distance-plot.py` – Visualization of coupling constants vs. distances  
- `*.csv` – Processed datasets used for training and testing  
- `geometryfile/` and `Z-0-geometry/` – Input molecular geometry data  

## Results
- XGBoost outperformed logistic regression, lasso regression, and random forest in terms of predictive accuracy.  
- Visualization plots (`distance_vs_coupling.png`, `pred_vs_actual.png`) show strong correlation between predicted and actual coupling constants for XGBoost.  
- Model performance summary is provided in `model_performance_summary.csv`.  

## Getting Started

1. **Clone the repository**  
   ```bash
   git clone https://github.com/Anil-Katwal/coupling-constant-prediction-using-Machine-learning/new/main?filename=README.md
   cd coupling-constant-prediction-using-Machine-learning
