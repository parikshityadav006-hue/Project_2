const burger = document.querySelector('.burger');
const menu = document.getElementById('menu');
burger.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  burger.setAttribute('aria-expanded', open);
});
menu.addEventListener('click', e => { if (e.target.tagName === 'A') { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); } });

const links = [...menu.querySelectorAll('a')];
const io = new IntersectionObserver(entries => {
  entries.forEach(en => {
    if (en.isIntersecting) {
      links.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
    }
  });
}, { rootMargin: '-45% 0px -50% 0px' });
['about', 'how', 'calculator', 'insights'].forEach(id => io.observe(document.getElementById(id)));

const TYPICAL = 2.0; 
document.getElementById('calc-form').addEventListener('submit', e => {
  e.preventDefault();
  const num = id => Math.max(0, parseFloat(document.getElementById(id).value) || 0);
  const travel = num('km') * parseFloat(document.getElementById('mode').value) * 365 / 1000;
  const power = num('kwh') * 0.8 * 12 / 1000;
  const food = parseFloat(document.getElementById('diet').value) * 365 / 1000;
  const parts = [['Travel', travel], ['Electricity', power], ['Food', food]];
  const total = travel + power + food;
  const top = parts.slice().sort((a, b) => b[1] - a[1])[0];
  const diff = Math.round(Math.abs(total / TYPICAL - 1) * 100);
  const compare = total > TYPICAL ? `${diff}% above` : `${diff}% below`;
  document.getElementById('result').innerHTML =
    `<p class="big">${total.toFixed(1)} <small>tonnes CO₂ per year</small></p>
     <div class="bars">${parts.map(p => `<div class="bar"><span>${p[0]}</span><i data-w="${(p[1] / total * 100) || 0}"></i><span>${p[1].toFixed(2)} t</span></div>`).join('')}</div>
     <p class="note">That is ${compare} a typical figure of about ${TYPICAL} tonnes. Your biggest share comes from ${top[0].toLowerCase()}.</p>`;
  requestAnimationFrame(() => document.querySelectorAll('.bar i').forEach(b => b.style.width = b.dataset.w + '%'));
});
