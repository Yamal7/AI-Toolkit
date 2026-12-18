// Wysokości w metrach co 200 m. Pomiędzy próbkami interpolujemy liniowo.
const heights = [
  840, 890, 860, 950, 970, 1040, 1120, 1090, 1160, 1180,
  1230, 1340, 1290, 1320, 1250, 1200, 1220, 1190, 1240, 1300,
  1390, 1440, 1420, 1510, 1590, 1620, 1710, 1680, 1740, 1770,
  1860, 1840, 1730, 1680, 1590, 1550, 1470, 1440, 1490, 1470,
  1560, 1580, 1640, 1530, 1510, 1430, 1370, 1280, 1250, 1190,
  1150, 1190, 1140, 1100, 1120, 1040, 970, 1000, 960, 940, 920
];
const byId = id => document.getElementById(id);
const distance = byId('distance');
const points = heights.map((h, i) => `${i * 20},${2100 - h}`).join(' ');
byId('outline').setAttribute('points', points);
byId('ridge').setAttribute('points', `0,1500 ${points} 1200,1500`);

function update() {
  const step = distance.valueAsNumber;
  const i = Math.floor(step / 2);
  const height = step % 2 ? (heights[i] + heights[i + 1]) / 2 : heights[i];
  const km = (step / 10).toFixed(1).replace('.', ',');
  const x = step / 120 * 100 + '%';
  const y = (2100 - height) / 1500 * 100 + '%';
  byId('km').textContent = km;
  byId('alt').textContent = height;
  distance.setAttribute('aria-valuetext', `${km} km, ${height} m n.p.m.`);
  distance.parentElement.style.setProperty('--position', x);
  byId('covered').setAttribute('width', step * 10);
  byId('marker').setAttribute('cx', x);
  byId('marker').setAttribute('cy', y);
  byId('guide').setAttribute('x1', x);
  byId('guide').setAttribute('x2', x);
  byId('guide').setAttribute('y1', y);
}

distance.addEventListener('input', update);
update();
