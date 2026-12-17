const pad = document.querySelector('canvas');
const ctx = pad.getContext('2d');
const output = document.querySelector('strong');
const scores = document.querySelector('#scores');
ctx.strokeStyle = '#caff9a';
ctx.lineCap = 'round';
ctx.lineWidth = 26;
let points = [];


function pixels() {
  // Center the stroke bounds and average alpha over each 8x8 feature cell.
  const bounds = axis => {
    const values = points.map(p => p[axis]);
    return [Math.min(...values) - 13, Math.max(...values) + 13];
  };
  const [left, right] = bounds(0);
  const [top, bottom] = bounds(1);
  const scale = Math.min(240 / (right - left), 310 / (bottom - top));
  const temp = document.createElement('canvas');
  temp.width = temp.height = 320;
  const c = temp.getContext('2d');
  c.translate(160, 160);
  c.scale(scale, scale);
  c.drawImage(pad, -(left + right) / 2, -(top + bottom) / 2);
  const data = c.getImageData(0, 0, 320, 320).data;
  const features = Array(64).fill(0);
  for (let i = 0; i < 320 * 320; i++) {
    const cell = Math.floor(i / 12800) * 8 + Math.floor((i % 320) / 40);
    features[cell] += data[i * 4 + 3] / (255 * 1600);
  }
  return features;
}

function draw(event) {
  const rect = pad.getBoundingClientRect();
  const p = [(event.clientX - rect.left) * 320 / rect.width,
             (event.clientY - rect.top) * 320 / rect.height];
  points.push(p);
  ctx.lineTo(...p);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(...p);
}
pad.onpointerdown = e => {
  pad.setPointerCapture(e.pointerId);
  ctx.beginPath();
  draw(e);
};
pad.onpointermove = e => {
  if (pad.hasPointerCapture(e.pointerId)) draw(e);
};
pad.onpointerup = e => {
  draw(e);
  const best = predict(pixels()).slice(0, 3);
  output.textContent = best[0].digit;
  scores.innerHTML = best.map(({digit, score}) =>
    `<div class="row">${digit}<i><b style="width:${100 * score}%"></b></i>${(100 * score).toFixed(1)}%</div>`).join('');
};
document.querySelector('#clear').onclick = () => {
  points = [];
  ctx.clearRect(0, 0, 320, 320);
  output.textContent = '—';
  scores.replaceChildren();
};
