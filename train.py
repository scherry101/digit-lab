"""Benchmark two classifiers and export a compact browser model."""
import json
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier

ROOT = Path(__file__).resolve().parent


def split():
    x, y = load_digits(return_X_y=True)
    return train_test_split(x / 16, y, stratify=y, random_state=42, test_size=0.2)


def train():
    x, test, y, labels = split()
    models = {'Logistic regression': LogisticRegression(max_iter=1000),
              '3-nearest neighbors': KNeighborsClassifier(n_neighbors=3)}
    scores = {name: cross_val_score(model, x, y, cv=5).mean()
              for name, model in models.items()}
    report = {'cv_accuracy': scores, 'training_size': len(y), 'test_size': len(labels)}
    # Deploy the compact linear model so no training records ship to clients.
    model = models['Logistic regression'].fit(x, y)
    predictions = model.predict(test)
    report.update(accuracy=accuracy_score(labels, predictions),
                  metrics=classification_report(labels, predictions, output_dict=True),
                  confusion=confusion_matrix(labels, predictions).tolist())
    weights = dict(w=model.coef_.round(8).tolist(), b=model.intercept_.round(8).tolist())
    (ROOT / 'model.js').write_text('const model = ' + json.dumps(weights) + ';\n')
    (ROOT / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(scores, report['accuracy'], report['metrics']['macro avg'])
    print(np.array(report['confusion']))


if __name__ == '__main__':
    train()
