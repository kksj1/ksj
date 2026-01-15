"""
Experiment Configuration for Cross-Regional Transformer Study
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"
MODELS_DIR = PROJECT_ROOT / "models"

# Create directories if not exist
for directory in [DATA_DIR, RESULTS_DIR, MODELS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Experiment settings
EXPERIMENT_CONFIG = {
    "model": {
        "name": "transformer",
        "type": "pretrained",  # Frozen pretrained model
        "source": "buildingsbench",
        "variant": "transformer-m",  # or "transformer-s"
        "freeze_weights": True,  # CRITICAL: No fine-tuning
    },

    "data": {
        "us_buildings": {
            "path": DATA_DIR / "us_buildings",
            "description": "US building data for evaluation",
            "expected_mape": 0.19,  # Approximately 19%
        },
        "kr_buildings": {
            "path": DATA_DIR / "kr_buildings",
            "description": "Korean building data for evaluation",
            "expected_mape": 0.13,  # Approximately 13%
        },
    },

    "forecasting": {
        "task": "STLF",  # Short-Term Load Forecasting
        "horizon": 24,  # 24 hours
        "input_window": 168,  # 1 week history
        "frequency": "1H",  # Hourly
    },

    "evaluation": {
        "metrics": ["mape", "rmse", "mae", "nrmse"],
        "primary_metric": "mape",
        "save_predictions": True,
        "save_errors": True,
    },

    "analysis": {
        "compute_data_complexity": True,
        "complexity_metrics": [
            "variance",
            "entropy",
            "autocorrelation",
            "outlier_ratio",
            "seasonality_strength",
        ],
        "visualize_results": True,
    },
}

# Hypothesis testing
HYPOTHESES = {
    "H1": {
        "name": "Cross-Regional Applicability",
        "test": "Check if MAPE on Korean data < 0.20 (20%)",
        "criterion": lambda mape_kr: mape_kr < 0.20,
    },
    "H2": {
        "name": "Data Complexity Effect",
        "test": "Check if Korean data has lower complexity than US data",
        "criterion": lambda complexity_us, complexity_kr: complexity_kr < complexity_us,
    },
    "H3": {
        "name": "Data Dependency > Model Capability",
        "test": "Check if MAPE difference correlates with complexity difference",
        "criterion": lambda corr: abs(corr) > 0.5,
    },
}

# Paths for specific data
US_DATA_PATH = str(DATA_DIR / "us_buildings")
KR_DATA_PATH = str(DATA_DIR / "kr_buildings")
MODEL_CHECKPOINT = str(MODELS_DIR / "transformer_pretrained.pth")

# Output paths
RESULTS_US = str(RESULTS_DIR / "us_results.json")
RESULTS_KR = str(RESULTS_DIR / "kr_results.json")
COMPLEXITY_ANALYSIS = str(RESULTS_DIR / "complexity_analysis.json")
FIGURES_DIR = str(RESULTS_DIR / "figures")

print(f"✅ Configuration loaded")
print(f"📁 Project root: {PROJECT_ROOT}")
print(f"📊 Results will be saved to: {RESULTS_DIR}")
