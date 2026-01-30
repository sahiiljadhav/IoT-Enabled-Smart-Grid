# Project Task List & Memory Bank ✅

**Project:** ML-enabled IoT Smart Grid — 168-hour window primary experiment

## Decisions (Memory Bank)
- **Primary window:** 168 hours (weekly) ✅
- **Ablation window:** 24 hours ✅
- **Final partial day:** Drop last 23 hours to preserve temporal consistency ✅
- **Advanced model priority:** LSTM (primary); CNN-LSTM optional if compute allows ✅
- **Evaluation metrics:** RMSE, MAE, R² ✅
- **Validation scheme:** Time-based split (Train 80% / Val 10% / Test 10%) + Rolling-origin CV (5 folds) ✅

---

## High-level Tasks
- [ ] 1. Data loading & QC (`notebooks/01_data_qc.ipynb`)
  - [ ] Parse `Timestamp`, set hourly index
  - [ ] Drop final 23 hours and save `data/clean.csv`
  - [ ] Missing-value table & imputation plan
  - [ ] Outlier detection summary
- [ ] 2. Feature engineering & windows (`scripts/data_utils.py`, `notebooks/02_feature_engineering.ipynb`)
  - [ ] 168h & 24h lag features
  - [ ] Rolling stats (24, 168)
  - [ ] Time features (hour_of_day, day_of_week)
  - [ ] Create sliding windows and save arrays
- [ ] 3. Baseline models (`notebooks/03_models_baseline.ipynb`, `scripts/models.py`)
  - [ ] Ridge (alpha grid)
  - [ ] Random Forest (grid)
  - [ ] Time-aware CV and metrics table
- [ ] 4. LSTM experiments (`notebooks/04_deep_models.ipynb`, `scripts/models.py`)
  - [ ] Implement model (LSTM(128)->LSTM(64)->Dense)
  - [ ] Hyperparameter search (limited random search)
  - [ ] Early stopping & best-model checkpointing
- [ ] 5. Optimization simulations (`notebooks/05_optimization_simulations.ipynb`)
  - [ ] Load shifting experiment
  - [ ] Renewable utilization experiment
  - [ ] Plot baseline vs optimized profiles
- [ ] 6. Anomaly detection (optional)
  - [ ] Isolation Forest baseline
  - [ ] LSTM Autoencoder for sequence anomalies
- [ ] 7. Figures & Tables for paper
  - [ ] Figure 1: Full-year `Energy_Efficiency_Score` with seasonal decomposition
  - [ ] Figure 2: Predicted vs Actual for representative week (LSTM vs best baseline)
  - [ ] Table 1: RMSE / MAE / R² for all models
- [ ] 8. Paper sections (Draft & polish)
  - [ ] Paste-ready "Experimental Setup" and "Results & Discussion"

---

## Notes & Reminders
- Use **time-based splits only**, do not randomize indices.
- Fit scalers on train set only and persist them.
- Save experiment metadata (hyperparams, seed, splits) to `experiments/`.
- Prioritize reproducibility and clarity (seed everything, log versions of libraries).

---

## How to use this file
- Update task checkboxes as you complete tasks.
- Add short notes to the bottom for ad-hoc decisions or anomalies.
