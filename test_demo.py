"""Run with Chromium and Playwright installed."""
import json

import numpy as np
from playwright.sync_api import sync_playwright
from sklearn.metrics import confusion_matrix

from train import ROOT, split


def test_demo():
    _, x, _, y = split()
    report = json.loads((ROOT / 'results.json').read_text())
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        page.goto((ROOT / 'index.html').as_uri())
        pred = page.evaluate('xs => xs.map(x => predict(x)[0].digit)', x.tolist())
        assert confusion_matrix(y, pred).tolist() == report['confusion']
        assert np.mean(y == pred) == report['accuracy']
        box = page.locator('canvas').bounding_box()
        page.mouse.move(box['x'] + 140, box['y'] + 30)
        page.mouse.down()
        page.mouse.move(box['x'] + 140, box['y'] + 260, steps=12)
        page.mouse.up()
        assert page.locator('.row').count() == 3
        page.click('#clear')
        assert page.inner_text('strong') == '—'
        browser.close()


if __name__ == '__main__':
    test_demo()
