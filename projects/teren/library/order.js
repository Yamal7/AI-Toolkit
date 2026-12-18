const order = document.querySelector('#order')
const tasks = [...order.querySelectorAll('input')]
const action = order.querySelector('#action')
const alertBox = order.querySelector('[role=alert]')
const key = 'teren.zl042'
const states = [
  ['Bez zasięgu', 'Zapisz raport', 'Zaznacz oba punkty, aby zapisać raport.'],
  ['Zapisano lokalnie', 'Przywróć zasięg', 'Raport czeka na tym urządzeniu. Biuro jeszcze go nie otrzymało.'],
  ['Wysłano do biura', 'Powtórz demo', 'Symulacja zakończona. Dane zostały na urządzeniu.']
]

let stage = 0
try {
  const saved = localStorage.getItem(key)
  if (saved === '1' || saved === '2') stage = Number(saved)
} catch {
  alertBox.textContent = 'Pamięć przeglądarki jest niedostępna.'
}

function update() {
  const count = tasks.filter(task => task.checked).length
  order.querySelector('output').textContent = count + '/2'
  action.disabled = count < 2
  order.querySelector('#hint').textContent = !stage && count === 2
    ? 'Raport zapisze się na tym urządzeniu.' : states[stage][2]
}

function display() {
  order.dataset.stage = stage
  order.querySelector('#status').textContent = states[stage][0]
  action.textContent = states[stage][1]
  for (const task of tasks) task.disabled = task.checked = stage > 0
  update()
}

order.addEventListener('change', update)
action.onclick = () => {
  const next = (stage + 1) % states.length
  try {
    if (next) localStorage.setItem(key, String(next))
    else localStorage.removeItem(key)
  } catch {
    alertBox.textContent = 'Nie udało się zmienić zapisu. Sprawdź pamięć przeglądarki.'
    return
  }
  alertBox.textContent = ''
  stage = next
  display()
  if (!stage) tasks[0].focus()
}
display()

for (const link of document.querySelectorAll('a[href="#demo"], #target')) {
  link.onclick = event => {
    event.preventDefault()
    order.focus({preventScroll: true})
    order.scrollIntoView({block: 'center'})
  }
}
