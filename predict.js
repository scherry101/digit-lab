function predict(x) {
  const logits = model.w.map((row, i) =>
    row.reduce((sum, weight, j) => sum + weight * x[j], model.b[i]));
  const exp = logits.map(v => Math.exp(v - Math.max(...logits)));
  const total = exp.reduce((a, b) => a + b);
  return exp.map((v, digit) => ({digit, score: v / total}))
    .sort((a, b) => b.score - a.score);
}
