# Design Team: Research Framework
## Cross-Regional Transformer Study

**Date**: 2026-01-15
**Agent**: Design Team
**Status**: Initial Research Design

---

## 1. Core Research Questions

### Primary Research Question (RQ1)
**How does a Transformer model pre-trained on US building data generalize to Korean building data in short-term load forecasting (STLF)?**

### Secondary Research Questions
- **RQ2**: What factors explain the difference in prediction error (MAPE) between US (~19%) and Korean (~13%) building datasets?
- **RQ3**: To what extent do dataset characteristics (complexity, variability, seasonality) influence Transformer performance independent of model architecture?

---

## 2. Research Hypotheses

### H1: Cross-Regional Applicability
**Statement**: A Transformer model pre-trained on large-scale US building data can be effectively applied to Korean building data without retraining (zero-shot transfer).

**Rationale**: Transformers learn generalizable temporal patterns that transcend regional boundaries.

**Measurable Outcome**: Successful STLF predictions on Korean data with reasonable accuracy (MAPE < 20%).

---

### H2: Error Difference Attribution to Data Structure
**Statement**: The lower prediction error on Korean building data (13% vs 19% on US data) is primarily attributable to structural simplicity and lower variability in the Korean dataset, rather than superior model adaptation.

**Rationale**:
- Korean building energy consumption may exhibit more regular patterns
- Fewer extreme weather variations or operational anomalies
- More homogeneous building stock characteristics

**Measurable Outcome**: Statistical analysis of data complexity metrics (variance, entropy, seasonality strength) correlates with MAPE differences.

---

### H3: Data-Centric Performance Dependency
**Statement**: Transformer model performance in STLF depends more critically on input data characteristics than on model architecture superiority.

**Rationale**: Model is held constant; only data varies. Performance differences must therefore stem from data properties.

**Measurable Outcome**: Consistent model behavior across regions, with performance variation explainable by data complexity analysis.

---

## 3. Experimental Structure: Model-Fixed, Data-Varying Design

### Core Principle
**CONSTANT**: Transformer model architecture, hyperparameters, and pre-trained weights
**VARIABLE**: Input dataset (US buildings → Korean buildings)

### Why This Design?
This controlled experimental approach allows us to isolate the impact of **data characteristics** on model performance, enabling rigorous interpretation of cross-regional generalization.

### Prohibited Interpretations
❌ "Transformer performs better on Korean data"
❌ "Model is superior for Korean building forecasting"
❌ "Korean data proves model superiority"

### Required Interpretations
✅ "Lower error reflects simpler data structure"
✅ "Performance difference indicates data complexity variation"
✅ "Cross-regional applicability demonstrated with region-specific performance profiles"

---

## 4. Research Logic Flow

```
┌─────────────────────────────────────────────────────┐
│ STARTING POINT: BuildingsBench                      │
│ - Transformer pre-trained on US building data       │
│ - Establishes baseline methodology                  │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ CONTRIBUTION: Cross-Regional Case Study             │
│ - Apply same model to Korean building data          │
│ - Compare performance profiles                      │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ ANALYSIS: Data-Centric Interpretation               │
│ - Analyze data complexity differences               │
│ - Explain MAPE variation (19% vs 13%)              │
└─────────────────┬───────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────┐
│ CONCLUSION: Generalization Insights                 │
│ - Model generalizes across regions                  │
│ - Performance depends on data characteristics       │
│ - Framework for cross-regional STLF evaluation      │
└─────────────────────────────────────────────────────┘
```

---

## 5. Methodology Framework

### Phase 1: Model Preparation
- Load pre-trained Transformer from BuildingsBench
- **Lock all model parameters** (no fine-tuning)
- Document exact configuration

### Phase 2: Data Application
- **Experiment A**: Apply model to US building data (baseline replication)
- **Experiment B**: Apply model to Korean building data (cross-regional test)
- Maintain identical preprocessing and evaluation protocols

### Phase 3: Performance Measurement
- Calculate MAPE for both regions
- Record prediction distributions
- Measure error patterns (temporal, magnitude)

### Phase 4: Data Complexity Analysis
- Statistical characterization of both datasets
  - Variance and standard deviation
  - Seasonal decomposition strength
  - Autocorrelation patterns
  - Outlier frequency
- Correlation analysis: complexity metrics ↔ MAPE

### Phase 5: Interpretation Framework
- Map performance differences to data characteristics
- Avoid model-superiority claims
- Emphasize generalization capability with context-dependent performance

---

## 6. Anchor Statement (Paper Core Message)

> **"A Transformer model pre-trained on US building data demonstrates cross-regional generalization to Korean building data, achieving lower prediction error (13% vs 19% MAPE). However, this performance difference should be interpreted as reflecting dataset complexity variation rather than model superiority, highlighting the critical role of data characteristics in determining forecasting accuracy."**

---

## 7. Contribution to Literature

### What This Study IS
✅ **Cross-regional generalization case study** for building energy forecasting
✅ **Data-centric analysis** of Transformer performance variation
✅ **Methodological framework** for evaluating zero-shot transfer in STLF
✅ **Empirical evidence** that data complexity influences model performance

### What This Study IS NOT
❌ A claim of superior model architecture
❌ A regional performance competition
❌ A proposal for new Transformer variants
❌ A benchmark-beating exercise

---

## 8. Risk Management: Avoiding Over-Interpretation

### Potential Reviewer Concerns
1. **"13% is lower than 19%, so model is better for Korea"**
   - **Response**: Performance reflects data structure, not model adaptation

2. **"This contradicts BuildingsBench results"**
   - **Response**: We extend, not contradict; different data = different complexity

3. **"Generalization claims require multiple regions"**
   - **Response**: This is a case study demonstrating feasibility; larger study needed

4. **"No statistical significance testing"**
   - **Response**: Include statistical tests for data complexity differences

### Limitations to Acknowledge
- Single-region comparison (US vs Korea only)
- Specific building types may not represent all building stock
- Temporal coverage limited to available data period
- No fine-tuning exploration (by design, but limits optimal performance)

---

## 9. Next Steps for Research Team

The Research Team should now:
1. **Deeply analyze BuildingsBench paper**
   - Understand their Transformer architecture
   - Document their training methodology
   - Identify how we position relative to their work

2. **Establish theoretical grounding**
   - Transfer learning literature
   - Zero-shot generalization concepts
   - Data complexity metrics in time series

3. **Refine hypotheses with citations**
   - Find supporting literature for H1, H2, H3
   - Identify gaps we address

---

## 10. Design Team Sign-Off

**Research Design Status**: ✅ COMPLETE
**Research Logic**: ✅ VALIDATED
**Methodology Framework**: ✅ ESTABLISHED
**Hypotheses**: ✅ DEFINED (H1, H2, H3)

**Clearance for Next Phase**: Research Team may proceed with literature review and theoretical grounding.

---

**Document Owner**: Design Team Agent
**Last Updated**: 2026-01-15
**Next Review**: After Research Team completes theoretical framework
