const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');

const progress = document.querySelector('.scroll-progress');
const chapterLinks = [...document.querySelectorAll('.nav-links a')];
const chapters = chapterLinks.map(link => document.querySelector(link.hash));
const header = document.querySelector('.site-header');
let scrollFrame = 0;

function updateReadingPosition() {
  scrollFrame = 0;
  const range = document.documentElement.scrollHeight - window.innerHeight;
  const fraction = range > 0 ? Math.max(0, Math.min(1, window.scrollY / range)) : 0;
  progress.style.transform = `scaleX(${fraction})`;

  const readingLine = header.offsetHeight + 52;
  const current = chapters.findLastIndex(chapter => chapter.getBoundingClientRect().top <= readingLine);
  chapterLinks.forEach((link, index) => {
    if (index === current) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}

function queueReadingPosition() {
  if (!scrollFrame) scrollFrame = requestAnimationFrame(updateReadingPosition);
}

window.addEventListener('scroll', queueReadingPosition, { passive: true });
window.addEventListener('resize', queueReadingPosition, { passive: true });
window.addEventListener('load', queueReadingPosition);
queueReadingPosition();

const contents = document.querySelector('.contents-dialog');
const contentsButton = document.querySelector('.contents-button');

if (typeof contents.showModal === 'function') {
  contentsButton.hidden = false;
  contentsButton.addEventListener('click', () => contents.showModal());
  contents.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link) return;
    contents.close();
    document.querySelector(link.hash).focus({ preventScroll: true });
  });
}

const tabList = document.querySelector('.atlas-tabs');
const tabs = [...tabList.querySelectorAll('[role="tab"]')];
const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')));

function selectTab(activeIndex) {
  tabs.forEach((tab, index) => {
    const selected = index === activeIndex;
    tab.setAttribute('aria-selected', String(selected));
    tab.tabIndex = selected ? 0 : -1;
    panels[index].hidden = !selected;
  });
  queueReadingPosition();
}

tabs.forEach((tab, index) => {
  panels[index].setAttribute('role', 'tabpanel');
  panels[index].setAttribute('aria-labelledby', tab.id);
  tab.addEventListener('click', () => selectTab(index));
  tab.addEventListener('keydown', event => {
    let nextIndex;
    switch (event.key) {
      case 'ArrowLeft': nextIndex = (index - 1 + tabs.length) % tabs.length; break;
      case 'ArrowRight': nextIndex = (index + 1) % tabs.length; break;
      case 'Home': nextIndex = 0; break;
      case 'End': nextIndex = tabs.length - 1; break;
      default: return;
    }
    event.preventDefault();
    selectTab(nextIndex);
    tabs[nextIndex].focus();
  });
});

selectTab(0);
tabList.hidden = false;

const newsList = document.querySelector('.news-list');
const editionTime = document.querySelector('.edition-date time');
const dateFormat = new Intl.DateTimeFormat('en', { dateStyle: 'medium', timeZone: 'UTC' });

function renderDate(time, value) {
  if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(`${value}T00:00:00Z`);
  if (!Number.isFinite(date.getTime())) return false;
  time.dateTime = value;
  time.textContent = dateFormat.format(date);
  return true;
}

function createNewsItem(item) {
  if (!item || typeof item.title !== 'string' || typeof item.url !== 'string') return null;
  const url = URL.canParse(item.url) ? new URL(item.url) : null;
  if (url?.protocol !== 'https:') return null;

  const entry = document.createElement('li');
  entry.className = 'news-item';

  const meta = document.createElement('div');
  meta.className = 'news-meta';
  const time = document.createElement('time');
  if (renderDate(time, item.date)) meta.append(time);
  if (typeof item.source === 'string') {
    const source = document.createElement('span');
    source.textContent = item.source;
    meta.append(source);
  }

  const copy = document.createElement('div');
  const heading = document.createElement('h3');
  const link = document.createElement('a');
  link.href = url.href;
  link.textContent = item.title;
  heading.append(link);
  copy.append(heading);
  if (typeof item.why === 'string') {
    const note = document.createElement('p');
    note.textContent = item.why;
    copy.append(note);
  }

  entry.append(meta, copy);
  return entry;
}

async function loadBriefing() {
  try {
    const response = await fetch('https://raw.githubusercontent.com/KaiWU5/Awesome-AI4AI/main/data/weekly_picks.json');
    if (!response.ok) return;
    const edition = await response.json();
    if (!Array.isArray(edition.items)) return;
    const entries = edition.items.map(createNewsItem).filter(Boolean).slice(0, 3);
    if (!entries.length) return;

    newsList.replaceChildren(...entries);
    newsList.hidden = false;
    editionTime.parentElement.hidden = !renderDate(editionTime, edition.updated);
    queueReadingPosition();
  } catch {
    // The full briefing and archive links are available in the static page.
  }
}

if ('IntersectionObserver' in window) {
  const briefingObserver = new IntersectionObserver(entries => {
    if (!entries.some(entry => entry.isIntersecting)) return;
    briefingObserver.disconnect();
    loadBriefing();
  }, { rootMargin: '700px 0px' });
  briefingObserver.observe(document.querySelector('.briefing'));
} else {
  loadBriefing();
}

const canvas = document.querySelector('#starfield');
const context = canvas.getContext('2d');
const stage = canvas.parentElement;
const controls = document.querySelector('.orbit-controls');
const motionToggle = document.querySelector('.motion-toggle');
const reset = document.querySelector('.orbit-reset');

if (context) {
  const fullTurn = Math.PI * 2;
  const initialAngle = -.27;
  const colors = ['157, 240, 206', '255, 188, 139'];
  let width = 0;
  let height = 0;
  let angle = initialAngle;
  let phase = 0;
  let frame = 0;
  let lastFrame = 0;
  let visible = true;
  let paused = motionPreference.matches;
  let pointerX;
  let seed = 42;

  function random() {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  }

  function orbitPoint(t, spread = 0, depth = 0) {
    const sine = Math.sin(t);
    return {
      x: sine * (.94 + spread),
      y: Math.sin(2 * t) * (.36 + spread * .55),
      z: Math.cos(t) * .19 + depth
    };
  }

  const dust = Array.from({ length: 140 }, () => ({
    x: random(),
    y: random(),
    size: .4 + random() * 1.15,
    opacity: .12 + random() * .28
  }));
  const particles = Array.from({ length: 1260 }, (_, index) => {
    const t = random() * fullTurn;
    const spread = (random() + random() + random() - 1.5) * .22;
    const depth = (random() - .5) * (.09 + Math.abs(Math.sin(t)) * .35);
    return {
      ...orbitPoint(t, spread, depth),
      t,
      color: colors[Number(t >= Math.PI)],
      size: .5 + random() ** 4 * 2.2,
      opacity: .19 + random() * .64,
      glows: index % 7 === 0
    };
  });
  const paths = colors.map((_, side) => Array.from({ length: 97 }, (_, index) => (
    orbitPoint(side * Math.PI + index / 96 * Math.PI)
  )));

  function project(point, scale, cos, sin) {
    const x = point.x * cos + point.z * sin;
    const z = point.z * cos - point.x * sin;
    const perspective = 1.05 + z * .16;
    return {
      x: width / 2 + (x * .97 + point.y * .15) * scale * perspective,
      y: height / 2 + (point.y * .97 - x * .15) * scale * perspective,
      depth: z
    };
  }

  function glow(x, y, radius, color, opacity) {
    const gradient = context.createRadialGradient(x, y, 0, x, y, radius);
    gradient.addColorStop(0, `rgba(${color}, ${opacity})`);
    gradient.addColorStop(1, `rgba(${color}, 0)`);
    context.fillStyle = gradient;
    context.fillRect(x - radius, y - radius, radius * 2, radius * 2);
  }

  function draw() {
    if (!width || !height) return;
    context.clearRect(0, 0, width, height);

    for (const point of dust) {
      context.fillStyle = `rgba(186, 214, 204, ${point.opacity})`;
      context.fillRect(point.x * width, point.y * height, point.size, point.size);
    }

    const scale = Math.min(width * .42, height * .77);
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    paths.forEach((path, index) => {
      context.beginPath();
      path.forEach((point, step) => {
        const { x, y } = project(point, scale, cos, sin);
        if (step === 0) context.moveTo(x, y);
        else context.lineTo(x, y);
      });
      context.lineWidth = 1.1;
      context.strokeStyle = `rgba(${colors[index]}, .44)`;
      context.stroke();
    });

    for (const point of particles) {
      const { x, y, depth } = project(point, scale, cos, sin);
      const pulse = .8 + .2 * Math.cos(point.t * 3 - phase);
      const opacity = point.opacity * pulse * (.83 + depth * .16);
      const size = point.size * (width < 420 ? .83 : 1);
      if (point.glows) glow(x, y, size * 6, point.color, opacity * .48);
      context.fillStyle = `rgba(${point.color}, ${opacity})`;
      context.fillRect(x - size / 2, y - size / 2, size, size);
    }

    [phase, phase + Math.PI].forEach(t => {
      const position = ((t % fullTurn) + fullTurn) % fullTurn;
      const color = colors[Number(position >= Math.PI)];
      const { x, y } = project(orbitPoint(position), scale, cos, sin);
      glow(x, y, 23, color, .68);
      context.fillStyle = `rgb(${color})`;
      context.beginPath();
      context.arc(x, y, 2.7, 0, fullTurn);
      context.fill();
    });
  }

  function animate(now) {
    if (!lastFrame || now - lastFrame >= 32) {
      const seconds = lastFrame ? Math.min(now - lastFrame, 68) / 1000 : 0;
      angle += seconds * .095;
      phase += seconds * .64;
      draw();
      lastFrame = now;
    }
    frame = requestAnimationFrame(animate);
  }

  function syncMotion() {
    cancelAnimationFrame(frame);
    lastFrame = 0;
    motionToggle.textContent = paused ? 'Play motion' : 'Pause motion';
    if (visible && !document.hidden && !paused && pointerX === undefined) {
      frame = requestAnimationFrame(animate);
    } else if (visible && !document.hidden) {
      draw();
    }
  }

  function resize() {
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    if (!width || !height) return;
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
    draw();
  }

  function resetView() {
    angle = initialAngle;
    phase = 0;
    draw();
  }

  canvas.removeAttribute('aria-hidden');
  canvas.setAttribute('role', 'img');
  canvas.setAttribute('aria-label', 'Two connected orbits for long-horizon agents and recursive self-improvement. Drag or use the left and right arrow keys to rotate.');
  canvas.tabIndex = 0;
  controls.hidden = false;
  stage.classList.add('is-drawn');

  canvas.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    angle += event.key === 'ArrowLeft' ? -.19 : .19;
    draw();
  });
  canvas.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    pointerX = event.clientX;
    canvas.setPointerCapture(event.pointerId);
    syncMotion();
  });
  canvas.addEventListener('pointermove', event => {
    if (!event.isPrimary || pointerX === undefined) return;
    angle += (event.clientX - pointerX) * .009;
    pointerX = event.clientX;
    draw();
  });
  canvas.addEventListener('lostpointercapture', () => {
    pointerX = undefined;
    syncMotion();
  });

  motionToggle.addEventListener('click', () => {
    paused = !paused;
    syncMotion();
  });
  reset.addEventListener('click', resetView);
  motionPreference.addEventListener('change', event => {
    paused = event.matches;
    syncMotion();
  });
  document.addEventListener('visibilitychange', syncMotion);
  new ResizeObserver(resize).observe(stage);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      syncMotion();
    }).observe(stage);
  }

  resize();
  syncMotion();
}
