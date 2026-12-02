(() => {
  'use strict';
  const reduceQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  const reduced = () => reduceQuery.matches;
  const slides = [...document.querySelectorAll('.slide')];
  const bgs = [...document.querySelectorAll('.bg')];
  const prevBtn = document.querySelector('#prev');
  const nextBtn = document.querySelector('#next');
  const counter = document.querySelector('#counter');
  const trail = document.querySelector('#tb-fg');
  let current = -1;
  let prevTimer;

  /* Formatação brasileira sem depender de espaços especiais. */
  function brl(value) {
    const fixed = (Math.round(value * 100) / 100).toFixed(2);
    const [int, dec] = fixed.split('.');
    return 'R$ ' + int.replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ',' + dec;
  }
  function pct(value, digits) {
    return value.toFixed(digits).replace('.', ',') + '%';
  }
  const formats = {brl, pct1: v => pct(v, 1), int: v => String(Math.round(v))};

  /* Mesma lógica da aba MinhaMeta: tabela do mês 0 ao 60 e CONT.SE dos saldos abaixo da meta. */
  function plan({price, discount, saved, income, share, rate}) {
    const goal = price * (1 - discount);
    const deposit = income * share;
    const invested = [saved];
    const plain = [saved];
    for (let month = 1; month <= 60; month += 1) {
      invested.push(invested[month - 1] * (1 + rate) + deposit);
      plain.push(plain[month - 1] + deposit);
    }
    const countBelow = rows => rows.filter(balance => balance < goal - 1e-9).length;
    return {goal, deposit, invested, plain, monthsInvesting: countBelow(invested), monthsPlain: countBelow(plain)};
  }
  const example = {price: 3000, discount: 0.10, saved: 300, income: 1500, share: 0.10, rate: 0.01};

  /* Contagem animada dos números. */
  function countUp(root) {
    root.querySelectorAll('[data-count]').forEach((el, n) => {
      const target = Number(el.dataset.count);
      const format = formats[el.dataset.format] || formats.int;
      if (reduced()) { el.textContent = format(target); return; }
      const start = performance.now() + 450 + n * 120;
      const duration = 1300;
      el.textContent = format(0);
      function tick(now) {
        if (!el.closest('.is-active')) { el.textContent = format(target); return; }
        const t = Math.min(1, Math.max(0, (now - start) / duration));
        const eased = 1 - Math.pow(1 - t, 3);
        el.textContent = format(t >= 1 ? target : target * eased);
        if (t < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }

  /* Navegação entre as etapas. */
  /* mode: 'push' para navegação do usuário (o botão Voltar do navegador volta uma etapa),
     'replace' na carga inicial e 'none' quando a etapa vem do próprio histórico. */
  function show(index, mode = 'push') {
    const next = Math.max(0, Math.min(slides.length - 1, index));
    if (next === current) return;
    const previous = current;
    current = next;
    slides.forEach((slide, i) => {
      const on = i === current;
      slide.classList.toggle('is-active', on);
      slide.setAttribute('aria-hidden', String(!on));
      if (on) slide.removeAttribute('inert'); else slide.setAttribute('inert', '');
    });
    clearTimeout(prevTimer);
    bgs.forEach((bg, i) => {
      bg.classList.remove('is-prev');
      if (i === current) bg.classList.add('is-on');
      else if (i === previous) { bg.classList.remove('is-on'); bg.classList.add('is-prev'); }
      else bg.classList.remove('is-on');
    });
    prevTimer = setTimeout(() => bgs.forEach(bg => bg.classList.remove('is-prev')), 1400);
    const slide = slides[current];
    slide.scrollTop = 0;
    countUp(slide);
    counter.textContent = `${current + 1} / ${slides.length}`;
    counter.setAttribute('aria-label', `Etapa ${current + 1} de ${slides.length}: ${slide.dataset.title}`);
    prevBtn.disabled = current === 0;
    nextBtn.disabled = current === slides.length - 1;
    trail.style.strokeDashoffset = String(1 - current / (slides.length - 1));
    const hash = '#' + slide.id;
    if (location.hash !== hash && mode !== 'none') {
      if (mode === 'replace' || previous === -1) history.replaceState(null, '', hash);
      else history.pushState(null, '', hash);
    }
    document.title = `${slide.dataset.title} | Minha Meta`;
  }
  slides.forEach(slide => slide.querySelectorAll('[data-anim]').forEach((el, i) => el.style.setProperty('--i', i)));
  const fromHash = () => Math.max(0, slides.findIndex(slide => '#' + slide.id === location.hash));
  window.addEventListener('popstate', () => show(fromHash(), 'none'));
  window.addEventListener('hashchange', () => show(fromHash(), 'none'));
  prevBtn.addEventListener('click', () => show(current - 1));
  nextBtn.addEventListener('click', () => show(current + 1));
  document.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const tag = event.target.tagName;
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag) || event.target.isContentEditable) return;
    const onButton = /^(BUTTON|A|SUMMARY)$/.test(tag);
    let target = null;
    if (event.key === 'ArrowRight' || event.key === 'PageDown' || (event.key === ' ' && !onButton)) target = current + 1;
    else if (event.key === 'ArrowLeft' || event.key === 'PageUp') target = current - 1;
    else if (event.key === 'Home') target = 0;
    else if (event.key === 'End') target = slides.length - 1;
    if (target === null) return;
    event.preventDefault();
    show(target);
  });
  let touch = null;
  const stage = document.querySelector('#stage');
  stage.addEventListener('touchstart', event => {
    if (event.touches.length !== 1 || event.target.closest('input')) { touch = null; return; }
    touch = {x: event.touches[0].clientX, y: event.touches[0].clientY};
  }, {passive: true});
  stage.addEventListener('touchend', event => {
    if (!touch) return;
    const dx = event.changedTouches[0].clientX - touch.x;
    const dy = event.changedTouches[0].clientY - touch.y;
    touch = null;
    if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.4) show(current + (dx < 0 ? 1 : -1));
  }, {passive: true});

  /* Meta escolhida: aparece na célula B1 e no simulador. */
  const chips = [...document.querySelectorAll('.chip')];
  chips.forEach(chip => chip.addEventListener('click', () => {
    chips.forEach(other => other.setAttribute('aria-pressed', String(other === chip)));
    document.querySelectorAll('[data-goal-name]').forEach(el => { el.textContent = chip.dataset.goal; });
  }));

  /* Perguntas com resposta revelada ao toque. */
  document.querySelectorAll('.q-btn').forEach(button => button.addEventListener('click', () => {
    const answer = document.getElementById(button.getAttribute('aria-controls'));
    answer.hidden = !answer.hidden;
    button.setAttribute('aria-expanded', String(!answer.hidden));
  }));

  /* Gráfico mês a mês em SVG: um eixo, três linhas, marcas nos meses 15 e 16. */
  let chartCompact = null;
  function drawChart() {
    const svg = document.querySelector('#chart');
    const compact = window.innerWidth < 600;
    if (compact === chartCompact) return;
    chartCompact = compact;
    svg.classList.toggle('compact', compact);
    svg.querySelectorAll(':scope > :not(desc)').forEach(el => el.remove());
    const NS = 'http://www.w3.org/2000/svg';
    const data = plan(example);
    const months = 20;
    const box = compact ? {l: 62, r: 14, t: 16, b: 40, w: 400, h: 300} : {l: 94, r: 22, t: 20, b: 50, w: 640, h: 340};
    svg.setAttribute('viewBox', `0 0 ${box.w} ${box.h}`);
    const yMax = 4000;
    const x = m => box.l + (m / months) * (box.w - box.l - box.r);
    const y = v => box.h - box.b - (v / yMax) * (box.h - box.t - box.b);
    const add = (name, attrs, text) => {
      const el = document.createElementNS(NS, name);
      Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, v));
      if (text) el.textContent = text;
      svg.appendChild(el);
      return el;
    };
    for (let v = 0; v <= yMax; v += 1000) {
      add('line', {class: v ? 'grid' : 'axis', x1: box.l, x2: box.w - box.r, y1: y(v), y2: y(v)});
      add('text', {x: box.l - 10, y: y(v) + 5, 'text-anchor': 'end'}, v ? brl(v).replace(',00', '') : 'R$ 0');
    }
    for (let m = 0; m <= months; m += 5) {
      add('line', {class: 'axis', x1: x(m), x2: x(m), y1: box.h - box.b, y2: box.h - box.b + 6});
      add('text', {x: x(m), y: box.h - box.b + (compact ? 24 : 26), 'text-anchor': 'middle'}, String(m));
    }
    add('text', {x: box.w - box.r, y: box.h - 4, 'text-anchor': 'end'}, 'mês');
    add('line', {class: 'goal-line-svg', x1: box.l, x2: box.w - box.r, y1: y(data.goal), y2: y(data.goal)});
    add('text', {class: 'lbl', x: box.l + 8, y: y(data.goal) - 10}, 'Meta à vista: ' + brl(data.goal));
    const line = rows => rows.slice(0, months + 1).map((v, m) => `${m ? 'L' : 'M'}${x(m).toFixed(1)} ${y(v).toFixed(1)}`).join(' ');
    add('path', {class: 'series', d: line(data.plain), stroke: '#f47230', pathLength: 1});
    add('path', {class: 'series', d: line(data.invested), stroke: '#257de0', pathLength: 1});
    const m15 = data.monthsInvesting;
    const m16 = data.monthsPlain;
    add('line', {class: 'mk', x1: x(m15), x2: x(m15), y1: y(data.invested[m15]), y2: box.h - box.b, stroke: '#9aa19c', 'stroke-dasharray': '3 4'});
    add('line', {class: 'mk', x1: x(m16), x2: x(m16), y1: y(data.plain[m16]), y2: box.h - box.b, stroke: '#9aa19c', 'stroke-dasharray': '3 4'});
    add('circle', {class: 'mk', cx: x(m15), cy: y(data.invested[m15]), r: 6, fill: '#257de0', stroke: '#fff', 'stroke-width': 2});
    add('circle', {class: 'mk', cx: x(m16), cy: y(data.plain[m16]), r: 6, fill: '#f47230', stroke: '#fff', 'stroke-width': 2});
    add('text', {class: 'mk lbl', x: x(m15) - 10, y: y(data.invested[m15]) - 34, 'text-anchor': 'end'}, `Mês ${m15}: ${brl(data.invested[m15])}`);
    add('text', {class: 'mk lbl', x: x(m16) + 10, y: y(data.plain[m16]) + 28}, `Mês ${m16}`);
    /* Mantém as linhas com 2 px na tela, qualquer que seja a escala do SVG. */
    const scale = box.w / (svg.clientWidth || box.w);
    svg.querySelectorAll('.series, .goal-line-svg').forEach(el => el.setAttribute('stroke-width', (2 * scale).toFixed(2)));
  }

  /* Caminho sinuoso da barra de progresso, refeito na largura real. */
  function drawTrail() {
    const svg = document.querySelector('#trailbar');
    const width = Math.max(60, Math.round(svg.getBoundingClientRect().width));
    const height = 34;
    const waves = Math.max(2, Math.round(width / 170));
    const step = (width - 12) / waves;
    let d = `M6 ${height / 2}`;
    for (let i = 0; i < waves; i += 1) {
      const x0 = 6 + i * step;
      const dir = i % 2 ? 1 : -1;
      d += ` C${(x0 + step / 3).toFixed(1)} ${height / 2 + dir * 11} ${(x0 + 2 * step / 3).toFixed(1)} ${height / 2 + dir * 11} ${(x0 + step).toFixed(1)} ${height / 2}`;
    }
    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    svg.querySelectorAll('path').forEach(path => path.setAttribute('d', d));
  }

  /* Simulador ligado aos controles deslizantes. */
  const fields = {
    price: ['#sim-preco', '#out-preco', v => brl(v), v => v],
    discount: ['#sim-desconto', '#out-desconto', v => pct(v, 0), v => v / 100],
    saved: ['#sim-guardado', '#out-guardado', v => brl(v), v => v],
    income: ['#sim-renda', '#out-renda', v => brl(v), v => v],
    share: ['#sim-parte', '#out-parte', v => pct(v, 0), v => v / 100],
    rate: ['#sim-taxa', '#out-taxa', v => pct(v, Number.isInteger(v) ? 0 : 1), v => v / 100]
  };
  const defaults = {};
  function months(n) { return n === 1 ? 'mês' : 'meses'; }
  function simulate() {
    const input = {};
    Object.entries(fields).forEach(([key, [inputSel, outSel, show, convert]]) => {
      const value = Number(document.querySelector(inputSel).value);
      document.querySelector(outSel).textContent = show(value);
      input[key] = convert(value);
    });
    const result = plan(input);
    const set = (id, n) => {
      const el = document.querySelector(id);
      el.textContent = String(n);
      el.dataset.months = String(n);
      document.querySelector(id + '-un').textContent = months(n);
    };
    set('#res-aplicando', result.monthsInvesting);
    set('#res-sem', result.monthsPlain);
    document.querySelector('#res-meta').textContent = brl(result.goal);
    document.querySelector('#res-deposito').textContent = brl(result.deposit);
    document.querySelector('#bar-aplicando').style.width = `${result.monthsInvesting / 61 * 100}%`;
    document.querySelector('#bar-sem').style.width = `${result.monthsPlain / 61 * 100}%`;
    const gain = result.monthsPlain - result.monthsInvesting;
    const notReached = result.monthsInvesting === 61 || result.monthsPlain === 61;
    document.querySelector('#res-warn').hidden = !notReached;
    /* Sem chegar à meta, só o aviso do 61 aparece. */
    document.querySelector('#res-ganho').hidden = notReached;
    document.querySelector('#res-ganho').textContent = result.monthsPlain === 0
      ? 'O que você já guardou cobre a meta: dá para pagar à vista hoje.'
      : gain > 0 ? `Os juros adiantam a meta em ${gain} ${months(gain)} (B16).` : 'Com esses números, os juros não adiantam a meta (B16 = 0).';
  }
  Object.values(fields).forEach(([inputSel]) => {
    const input = document.querySelector(inputSel);
    defaults[inputSel] = input.value;
    input.addEventListener('input', simulate);
  });
  document.querySelector('#sim-reset').addEventListener('click', () => {
    Object.entries(defaults).forEach(([sel, value]) => { document.querySelector(sel).value = value; });
    simulate();
  });
  document.querySelector('#sim').addEventListener('submit', event => event.preventDefault());

  /* Partículas: moedas, pétalas, balões e brilhos que fogem de leve do ponteiro. */
  function particles() {
    const canvas = document.querySelector('#particles');
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    let w = 0;
    let h = 0;
    let dpr = 1;
    let items = [];
    let running = false;
    const pointer = {x: -9999, y: -9999, px: 0, py: 0};
    const colors = {coin: '#e9b949', petal: '#f2b3bd', balloon: ['#c9b6e4', '#8fd1b3', '#f4a679'], spark: '#fff6d6'};
    function make(randomY) {
      const kinds = ['coin', 'coin', 'petal', 'petal', 'spark', 'spark', 'balloon'];
      const kind = kinds[Math.floor(Math.random() * kinds.length)];
      const depth = 0.4 + Math.random() * 0.8;
      return {
        kind, depth, x: Math.random() * w, y: randomY ? Math.random() * h : (kind === 'balloon' ? h + 30 : -30),
        vx: (Math.random() - 0.5) * 0.25, vy: kind === 'balloon' ? -(0.25 + Math.random() * 0.3) : 0.2 + Math.random() * 0.35,
        size: (kind === 'spark' ? 3 : kind === 'balloon' ? 9 : 6) * depth + 2, spin: Math.random() * Math.PI * 2,
        vs: (Math.random() - 0.5) * 0.03, phase: Math.random() * 10, ox: 0, oy: 0,
        color: kind === 'balloon' ? colors.balloon[Math.floor(Math.random() * 3)] : colors[kind]
      };
    }
    function resize() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = window.innerWidth;
      h = window.innerHeight;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.round(Math.min(46, Math.max(16, w * h / 32000)));
      items = Array.from({length: count}, () => make(true));
    }
    function draw(p, t) {
      ctx.save();
      ctx.translate(p.x + p.ox + pointer.px * 14 * p.depth, p.y + p.oy + pointer.py * 10 * p.depth);
      ctx.globalAlpha = 0.55 + p.depth * 0.35;
      if (p.kind === 'coin') {
        ctx.scale(Math.abs(Math.cos(p.spin)) * 0.8 + 0.2, 1);
        ctx.fillStyle = p.color;
        ctx.strokeStyle = '#a7781b';
        ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.arc(0, 0, p.size, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
        ctx.beginPath(); ctx.arc(0, 0, p.size * 0.55, 0, Math.PI * 2); ctx.stroke();
      } else if (p.kind === 'petal') {
        ctx.rotate(p.spin);
        ctx.fillStyle = p.color;
        ctx.beginPath(); ctx.ellipse(0, 0, p.size, p.size * 0.5, 0, 0, Math.PI * 2); ctx.fill();
      } else if (p.kind === 'balloon') {
        ctx.rotate(Math.sin(t / 1300 + p.phase) * 0.08);
        ctx.strokeStyle = '#6b5a4a';
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(0, p.size); ctx.lineTo(0, p.size * 2.3); ctx.stroke();
        ctx.fillStyle = p.color;
        ctx.beginPath(); ctx.ellipse(0, 0, p.size * 0.82, p.size, 0, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#a8693d';
        ctx.fillRect(-p.size * 0.25, p.size * 2.3, p.size * 0.5, p.size * 0.4);
      } else {
        const s = p.size * (0.7 + 0.3 * Math.sin(t / 400 + p.phase));
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.moveTo(0, -s * 2); ctx.quadraticCurveTo(0, 0, s * 2, 0); ctx.quadraticCurveTo(0, 0, 0, s * 2);
        ctx.quadraticCurveTo(0, 0, -s * 2, 0); ctx.quadraticCurveTo(0, 0, 0, -s * 2); ctx.fill();
      }
      ctx.restore();
    }
    function frame(t) {
      if (!running) return;
      ctx.clearRect(0, 0, w, h);
      items.forEach((p, i) => {
        p.x += p.vx + Math.sin(t / 2000 + p.phase) * 0.25 * p.depth;
        p.y += p.vy * p.depth;
        p.spin += p.vs;
        const dx = p.x - pointer.x;
        const dy = p.y - pointer.y;
        const dist = Math.hypot(dx, dy);
        if (dist < 140 && dist > 0.1) { p.ox += (dx / dist) * 1.4; p.oy += (dy / dist) * 1.4; }
        p.ox *= 0.94; p.oy *= 0.94;
        if (p.y > h + 40 || p.y < -60 || p.x < -60 || p.x > w + 60) items[i] = make(false);
        draw(p, t);
      });
      requestAnimationFrame(frame);
    }
    function start() {
      if (running || reduced() || document.hidden) return;
      running = true;
      requestAnimationFrame(frame);
    }
    function stop() { running = false; ctx.clearRect(0, 0, w, h); }
    window.addEventListener('resize', resize);
    window.addEventListener('pointermove', event => {
      pointer.x = event.clientX; pointer.y = event.clientY;
      pointer.px = event.clientX / w - 0.5; pointer.py = event.clientY / h - 0.5;
    }, {passive: true});
    document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
    reduceQuery.addEventListener('change', () => (reduced() ? stop() : start()));
    resize();
    start();
  }

  drawChart();
  drawTrail();
  window.addEventListener('resize', () => { drawChart(); drawTrail(); });
  simulate();
  particles();
  show(fromHash(), 'replace');
})();
