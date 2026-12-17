"""Check the JavaScript predictions against the Python confusion matrix."""
import json
import subprocess

from sklearn.metrics import confusion_matrix

from train import ROOT, split

_, test, _, labels = split()
script = (ROOT / 'model.js').read_text() + (ROOT / 'predict.js').read_text()
script += """
const xs = JSON.parse(require('fs').readFileSync(0, 'utf8'));
console.log(JSON.stringify(xs.map(x => predict(x)[0].digit)));
"""
predicted = json.loads(subprocess.check_output(
    ['node', '-e', script], text=True, input=json.dumps(test.tolist())))
expected = json.loads((ROOT / 'results.json').read_text())
assert confusion_matrix(labels, predicted).tolist() == expected['confusion']
print('JavaScript reproduced the confusion matrix on all 360 examples.')
