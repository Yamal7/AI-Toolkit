// Fikcyjna rzeźba terenu. Stałe ziarno zachowuje ten sam kadr przy każdym otwarciu.
function drawRelief(canvas) {
  const {width, height} = canvas
  const ctx = canvas.getContext('2d')
  const image = ctx.createImageData(width, height)
  let seed = 41
  function random() {
    seed = (seed * 16807) % 2147483647
    return seed / 2147483647
  }
  const lattice = Float32Array.from({length: 65536}, random)
  const smooth = t => t * t * (3 - 2 * t)
  const mix = (a, b, t) => a + t * (b - a)
  const at = (u, v) => lattice[(u & 255) + (v & 255) * 256]
  function noise(x, y) {
    const i = Math.floor(x), j = Math.floor(y)
    const t = smooth(x - i)
    return mix(mix(at(i,j), at(i+1,j), t), mix(at(i,j+1), at(i+1,j+1), t), smooth(y - j))
  }

  const relief = new Float32Array(width * height)
  const valley = new Float32Array(width * height)
  for (let i = 0; i < relief.length; i++) {
    const x = i % width, y = Math.floor(i / width)
    const u = x + noise(x/112,y/112) * 51, v = y + noise(y/99,x/99) * 55
    const d = Math.abs(u + v * .74 - 1070 + Math.sin(v/65)*18)
    valley[i] = d
    relief[i] = Math.min(d, 370) * .38 + 136 * noise(u/228,v/190) +
      39 * noise(u/110,v/103) + 10 * noise(x/40,y/40) + 3 * noise(x/17,y/17)
  }

  for (let i = 0; i < relief.length; i++) {
    const x = i % width, y = Math.floor(i / width)
    const dx = x ? relief[i] - relief[i-1] : 0
    const dy = y ? relief[i] - relief[i-width] : 0
    const forest = valley[i] + 85 * noise(x/79,y/79) + 38 * noise(y/23,x/23) + random()*17 > 176
    const line = Math.abs(relief[i] - 13 * Math.round(relief[i] / 13))
    const ink = Math.max(0, 1 - line / (Math.hypot(dx, dy) + .1))
    const shade = Math.min(42, (dx + dy) * 19) + (random() - .5) * (forest ? 23 : 10) - ink * 41
    image.data[4*i] = (forest ? 166 : 232) + shade
    image.data[4*i+1] = (forest ? 189 : 230) + shade
    image.data[4*i+2] = (forest ? 149 : 205) + shade
    image.data[4*i+3] = 255
  }
  ctx.putImageData(image, 0, 0)
}
drawRelief(document.querySelector('canvas'))

const zoomButtons = document.querySelectorAll('.zoom button')
let zoom = 0
function magnify(level) {
  zoom = level
  document.querySelector('.land').style.scale = 1.35 ** level
  zoomButtons[0].disabled = level === 2
  zoomButtons[1].disabled = level === 0
}
zoomButtons[0].onclick = () => magnify(zoom + 1)
zoomButtons[1].onclick = () => magnify(zoom - 1)
magnify(0)
