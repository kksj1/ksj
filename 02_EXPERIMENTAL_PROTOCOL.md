# Experimental Protocol: Model-Fixed, Data-Varying Design
## Cross-Regional Transformer Generalization Study

**Version**: 1.0
**Date**: 2026-01-15
**Agent**: Design Team
**Status**: Protocol Established

---

## 1. Experimental Design Principle

### Core Constraint
```
CONSTANT (Fixed)          VARIABLE (Changing)
─────────────────         ───────────────────
Model Architecture   ───► Dataset Region
Hyperparameters      ───► Data Characteristics
Pre-trained Weights  ───► Building Types
Evaluation Metrics   ───► Temporal Coverage
```

### Scientific Rationale
By holding the model constant and varying only the input data source, we can **isolate and attribute performance differences exclusively to dataset characteristics**, enabling clean interpretation of cross-regional generalization.

---

## 2. Model Configuration (LOCKED)

### Transformer Architecture
**Model Source**: BuildingsBench pre-trained Transformer
**Training Dataset**: US building energy consumption data
**Architecture Details** (to be documented by Development Team):
- Number of layers
- Attention heads
- Embedding dimensions
- Positional encoding scheme
- Context window length

### Frozen Parameters
```python
# CRITICAL: All model parameters must remain frozen
for param in model.parameters():
    param.requires_grad = False
```

**No fine-tuning allowed** - This is a zero-shot transfer study.

### Configuration Lock Verification
Development Team must:
1. Load pre-trained checkpoint
2. Verify no gradient updates occur
3. Document exact model configuration
4. Create configuration hash/checksum for reproducibility

---

## 3. Dataset Configuration (VARIABLE)

### Experiment A: US Building Data (Baseline)
**Purpose**: Replicate BuildingsBench performance baseline
**Expected MAPE**: ~19% (based on benchmark results)

**Dataset Characteristics**:
- Region: United States
- Building Types: [to be specified by Development Team]
- Temporal Coverage: [to be specified]
- Sampling Frequency: Hourly
- Number of Buildings: [to be specified]

**Preprocessing Pipeline**:
1. Load raw US building energy data
2. Handle missing values (method: [to be specified])
3. Normalize/standardize (method: [to be specified])
4. Create temporal features (hour, day, month, etc.)
5. Split: Train / Validation / Test

### Experiment B: Korean Building Data (Cross-Regional Test)
**Purpose**: Evaluate zero-shot generalization to Korean region
**Expected MAPE**: ~13% (preliminary results)

**Dataset Characteristics**:
- Region: South Korea
- Building Types: [to be specified by Development Team]
- Temporal Coverage: [to be specified]
- Sampling Frequency: Hourly
- Number of Buildings: [to be specified]

**Preprocessing Pipeline**:
**CRITICAL**: Must use **identical** preprocessing as Experiment A
1. Load raw Korean building energy data
2. Handle missing values (same method as US data)
3. Normalize/standardize (same method as US data)
4. Create temporal features (same features as US data)
5. Split: Train / Validation / Test (same ratios)

### Data Consistency Checklist
- [ ] Same feature engineering pipeline
- [ ] Same normalization parameters (fit on training, apply to test)
- [ ] Same temporal features
- [ ] Same context window length
- [ ] Same prediction horizon
- [ ] Same evaluation metrics

---

## 4. Evaluation Protocol (STANDARDIZED)

### Primary Metric: MAPE (Mean Absolute Percentage Error)
```
MAPE = (100% / n) * Σ |y_true - y_pred| / |y_true|
```

**Why MAPE?**
- Scale-independent (enables fair US vs Korea comparison)
- Interpretable as percentage error
- Standard in energy forecasting literature
- Used by BuildingsBench (ensures comparability)

### Secondary Metrics (for deeper analysis)
- **MAE** (Mean Absolute Error): Absolute error magnitude
- **RMSE** (Root Mean Squared Error): Penalizes large errors
- **R²** (Coefficient of Determination): Variance explained
- **Coverage** (for probabilistic forecasts): Prediction interval accuracy

### Evaluation Breakdown
Report MAPE separately for:
1. **Overall**: All test samples
2. **By Season**: Winter / Spring / Summer / Fall
3. **By Day Type**: Weekday / Weekend
4. **By Hour**: Peak hours / Off-peak hours
5. **By Building Type**: (if multiple types exist)

This granular breakdown enables nuanced interpretation of when/where the model performs differently across regions.

---

## 5. Experimental Execution Plan

### Stage 1: Environment Setup
```bash
# Create isolated environment
conda create -n transformer-paper python=3.9
conda activate transformer-paper

# Install dependencies
pip install torch pandas numpy scikit-learn matplotlib seaborn
pip install buildingsbench  # or custom installation
```

### Stage 2: Model Loading and Verification
```python
# Load pre-trained model
model = load_buildingsbench_transformer()

# Freeze all parameters
model.eval()
for param in model.parameters():
    param.requires_grad = False

# Verify model state
assert not any(p.requires_grad for p in model.parameters())
print("✓ Model frozen successfully")
```

### Stage 3: Data Loading and Preprocessing
```python
# Load US data
us_data = load_us_building_data()
us_processed = preprocess_pipeline(us_data)

# Load Korean data (SAME PIPELINE)
kr_data = load_korean_building_data()
kr_processed = preprocess_pipeline(kr_data)  # identical function

# Verify consistency
assert us_processed.columns == kr_processed.columns
print("✓ Data preprocessing consistent")
```

### Stage 4: Experiment Execution
```python
# Experiment A: US Buildings
us_predictions = model.predict(us_processed)
us_mape = calculate_mape(us_processed.y_true, us_predictions)

# Experiment B: Korean Buildings
kr_predictions = model.predict(kr_processed)
kr_mape = calculate_mape(kr_processed.y_true, kr_predictions)

# Record results
results = {
    'US_MAPE': us_mape,
    'KR_MAPE': kr_mape,
    'Difference': us_mape - kr_mape
}
```

### Stage 5: Statistical Validation
```python
# Bootstrap confidence intervals
us_mape_ci = bootstrap_mape(us_processed, model, n_iterations=1000)
kr_mape_ci = bootstrap_mape(kr_processed, model, n_iterations=1000)

# Significance testing
# NOTE: Not testing if one is "better", but if they're "different"
statistical_test_results = compare_distributions(us_mape, kr_mape)
```

---

## 6. Data Complexity Analysis Protocol

To support H2 (error difference due to data structure), we must analyze dataset characteristics.

### Complexity Metrics to Calculate

#### 6.1 Variability Metrics
```python
# Standard deviation of load values
std_us = us_data['load'].std()
std_kr = kr_data['load'].std()

# Coefficient of variation (normalized variability)
cv_us = std_us / us_data['load'].mean()
cv_kr = std_kr / kr_data['load'].mean()
```

#### 6.2 Seasonality Strength
```python
from statsmodels.tsa.seasonal import seasonal_decompose

# Decompose time series
decomp_us = seasonal_decompose(us_data['load'], model='additive')
decomp_kr = seasonal_decompose(kr_data['load'], model='additive')

# Calculate seasonality strength
season_strength_us = decomp_us.seasonal.std() / decomp_us.resid.std()
season_strength_kr = decomp_kr.seasonal.std() / decomp_kr.resid.std()
```

#### 6.3 Autocorrelation Patterns
```python
from statsmodels.graphics.tsaplots import acf

# Calculate autocorrelation
acf_us = acf(us_data['load'], nlags=168)  # 1 week
acf_kr = acf(kr_data['load'], nlags=168)

# Compare decay rates (how quickly autocorrelation drops)
acf_decay_us = calculate_decay_rate(acf_us)
acf_decay_kr = calculate_decay_rate(acf_kr)
```

#### 6.4 Outlier Frequency
```python
# Identify outliers using IQR method
outliers_us = identify_outliers(us_data['load'])
outliers_kr = identify_outliers(kr_data['load'])

# Calculate outlier rates
outlier_rate_us = len(outliers_us) / len(us_data)
outlier_rate_kr = len(outliers_kr) / len(kr_data)
```

#### 6.5 Entropy (Unpredictability)
```python
from scipy.stats import entropy

# Discretize load values and calculate entropy
entropy_us = calculate_discrete_entropy(us_data['load'])
entropy_kr = calculate_discrete_entropy(kr_data['load'])
```

### Correlation Analysis
```python
# Create complexity dataframe
complexity_df = pd.DataFrame({
    'Region': ['US', 'Korea'],
    'MAPE': [us_mape, kr_mape],
    'Std_Dev': [std_us, std_kr],
    'CV': [cv_us, cv_kr],
    'Seasonality': [season_strength_us, season_strength_kr],
    'ACF_Decay': [acf_decay_us, acf_decay_kr],
    'Outlier_Rate': [outlier_rate_us, outlier_rate_kr],
    'Entropy': [entropy_us, entropy_kr]
})

# Calculate correlations between complexity and MAPE
correlations = complexity_df.corr()['MAPE']
```

**Expected Finding**: Higher data complexity metrics should correlate with higher MAPE, supporting H2.

---

## 7. Reproducibility Requirements

### Code Repository Structure
```
transformer-paper/
├── data/
│   ├── us_buildings/
│   └── korean_buildings/
├── models/
│   └── pretrained_transformer.pth
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── model.py
│   ├── evaluation.py
│   └── complexity_analysis.py
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_verification.ipynb
│   └── 03_results_analysis.ipynb
├── results/
│   ├── us_predictions.csv
│   ├── kr_predictions.csv
│   └── complexity_metrics.csv
├── requirements.txt
├── README.md
└── run_experiments.sh
```

### Documentation Requirements
1. **README.md**: Complete setup and execution instructions
2. **requirements.txt**: Exact dependency versions
3. **Data provenance**: Source and version of US/Korean datasets
4. **Model provenance**: Exact BuildingsBench checkpoint used
5. **Random seeds**: Document all random seeds for reproducibility

### Reproducibility Checklist
- [ ] Code runs with single command: `bash run_experiments.sh`
- [ ] Results match reported values within 0.1% MAPE
- [ ] All figures regenerate exactly
- [ ] Complexity metrics recompute identically
- [ ] Statistical tests produce same p-values

---

## 8. Interpretation Guidelines (Critical for Paper Writing Team)

### Correct Interpretations ✅
1. **"The pre-trained model generalizes to Korean data, demonstrating cross-regional applicability."**
   - Evidence: Model produces reasonable MAPE (13%) on unseen region

2. **"Lower MAPE on Korean data (13% vs 19%) reflects simpler data structure."**
   - Evidence: Complexity analysis shows lower variability, stronger seasonality in Korean data

3. **"Performance variation across regions highlights the importance of data characteristics in forecasting accuracy."**
   - Evidence: Held model constant; only data changed; MAPE changed

4. **"Zero-shot transfer is feasible but region-specific performance profiles emerge."**
   - Evidence: No fine-tuning required, but different error rates

### Incorrect Interpretations ❌
1. **"The model is better suited for Korean buildings."**
   - Why wrong: Model wasn't trained on Korean data; can't claim suitability

2. **"Korean data proves the model is superior."**
   - Why wrong: Model is constant; data properties explain difference

3. **"We achieved better performance than BuildingsBench."**
   - Why wrong: Different datasets; not comparable as competition

4. **"Transformers outperform other models on Korean data."**
   - Why wrong: No comparison with other models conducted

### Hedge Language Required
- "suggests" rather than "proves"
- "consistent with" rather than "confirms"
- "may indicate" rather than "demonstrates conclusively"
- "preliminary evidence" for single case study

---

## 9. Risk Mitigation Strategies

### Risk 1: Data Leakage
**Mitigation**:
- Strict temporal split (no future data in training)
- Verify no overlap between train/test buildings
- Document split strategy clearly

### Risk 2: Preprocessing Inconsistency
**Mitigation**:
- Use shared preprocessing function for both datasets
- Unit tests for preprocessing pipeline
- Validation Team must verify consistency

### Risk 3: Model State Corruption
**Mitigation**:
- Reload model from checkpoint before each experiment
- Verify no weight changes occur
- Assert gradients remain disabled

### Risk 4: Cherry-Picking Results
**Mitigation**:
- Report all metrics (not just MAPE)
- Include failure cases or poor predictions
- Show distribution of errors, not just means

### Risk 5: Statistical Over-Interpretation
**Mitigation**:
- Calculate confidence intervals
- Report effect sizes, not just significance
- Acknowledge small sample (2 regions only)

---

## 10. Design Team Sign-Off

**Experimental Protocol Status**: ✅ COMPLETE
**Model-Fixed Design**: ✅ VALIDATED
**Data-Varying Structure**: ✅ ESTABLISHED
**Evaluation Metrics**: ✅ STANDARDIZED
**Complexity Analysis**: ✅ PLANNED
**Reproducibility**: ✅ REQUIREMENTS SET

**Clearance for Development Team**: Proceed with implementation following this protocol exactly.

---

## 11. Success Criteria

This experimental protocol will be considered successfully executed if:

1. ✅ Model weights remain frozen throughout
2. ✅ MAPE values are obtained for both US and Korean data
3. ✅ MAPE difference is statistically characterized
4. ✅ Data complexity metrics explain MAPE variation
5. ✅ All code is reproducible with documentation
6. ✅ No over-interpretation of results occurs
7. ✅ Results support H1, H2, H3 or clearly indicate where they fail

**If any criterion fails, the Validation Team must flag it before paper writing begins.**

---

**Document Owner**: Design Team Agent
**Last Updated**: 2026-01-15
**Next Review**: After Development Team completes implementation
**Approval Required From**: Validation Team (before publishing results)
