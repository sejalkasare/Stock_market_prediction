from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)

def evaluate_model(model, X_test, y_test, model_name):
    pred = model.predict(X_test)
    if hasattr(model, "predict_proba"):
        auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])
    else:
        auc = float("nan")

    metrics = {
        "Model": model_name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred, zero_division=0),
        "Recall": recall_score(y_test, pred, zero_division=0),
        "F1": f1_score(y_test, pred, zero_division=0),
        "ROC_AUC": auc,
    }
    return metrics, pred

def save_confusion_matrix(y_test, pred, model_name, path: Path):
    cm = confusion_matrix(y_test, pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.title(f"Confusion Matrix - {model_name}")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()

def save_results(results, path: Path):
    pd.DataFrame(results).to_csv(path, index=False)

def save_classification_report(y_test, pred, path: Path):
    report = classification_report(
        y_test, pred, target_names=["DOWN", "UP"], zero_division=0
    )
    path.write_text(report, encoding="utf-8")
