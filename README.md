# Digit Lab

Draw a digit and see the model’s top three guesses. Download and unzip the repository, then open **index.html** in a browser. No server, account, or Python installation is needed to draw.

## What the model learned

The [scikit-learn digits dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) contains 1,797 labeled 8 × 8 images from the UCI optical recognition dataset. Each pixel intensity is divided by 16. A stratified split with seed 42 reserves 360 images for evaluation.

| Model | Mean accuracy across 5 folds on 1,437 training images |
| --- | ---: |
| Logistic regression | 96.24% |
| 3-nearest neighbors | 98.82% |

Nearest neighbors won on accuracy. The demo uses logistic regression because it stores just 640 coefficients and 10 intercepts, and each prediction needs only ten dot products plus softmax.

On the held-out set the deployed classifier got **344/360 correct (95.56%)**, with a macro F1 of **0.955**. It misread three 8s as 1s. See [class metrics and confusion matrix](results.json) for all errors. Rows are true digits and columns are predictions.

## From strokes to scores

JavaScript centers the drawing, preserves its aspect ratio and averages opacity in 64 cells. The model scores those cells directly in the browser. Drawings never leave the device.

The benchmark uses dataset images. It does not measure mouse or touchscreen accuracy. Thin strokes and different writing styles can cause confident mistakes. The random image split also does not establish performance on entirely new writers. A useful follow-up would collect consented drawings from separate groups of writers for tuning and evaluation.

## Reproduce

Use Python 3.12 and Node.js in the project directory. The first command installs the training dependencies in your active environment.

```sh
python -m pip install -r requirements.txt
python train.py
python verify.py
```

Training regenerates model.js and results.json. The verification script runs the JavaScript classifier on the held-out data and checks its confusion matrix against Python's.

For an optional browser smoke test that exercises drawing and clearing the canvas, run these commands.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_demo.py
```
