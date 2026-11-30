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
  const colors = ['159, 190, 255', '188, 162, 255', '225, 239, 255'];
  const halos = colors.map(color => {
    const sprite = document.createElement('canvas');
    sprite.width = sprite.height = 48;
    const brush = sprite.getContext('2d');
    const gradient = brush.createRadialGradient(24, 24, 0, 24, 24, 24);
    gradient.addColorStop(0, '#fff');
    gradient.addColorStop(.1, `rgba(${color}, .94)`);
    gradient.addColorStop(.27, `rgba(${color}, .42)`);
    gradient.addColorStop(1, `rgba(${color}, 0)`);
    brush.fillStyle = gradient;
    brush.fillRect(0, 0, 48, 48);
    return sprite;
  });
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

  const dust = Array.from({ length: 260 }, () => ({
    x: random(),
    y: random(),
    size: .35 + random() ** 2 * 1.55,
    opacity: .12 + random() * .39
  }));
  const particles = Array.from({ length: 1740 }, () => {
    const t = random() * fullTurn;
    const spread = (random() + random() + random() - 1.5) * .29;
    const depth = (random() - .5) * (.15 + Math.abs(Math.sin(t)) * .41);
    return {
      ...orbitPoint(t, spread, depth),
      t,
      color: random() < .57 ? 2 : Number(t >= Math.PI),
      size: .65 + random() ** 3 * 2.25,
      opacity: .28 + random() * .58,
      glows: random() < .17
    };
  });

  function project(point, scale, cos, sin) {
    const x = point.x * cos + point.z * sin;
    const z = point.z * cos - point.x * sin;
    const perspective = 1.04 + z * .2;
    return {
      x: width / 2 + (x * .91 + point.y * .31) * scale * perspective,
      y: height * (width < 620 ? .35 : .4) + (point.y * .91 - x * .31) * scale * perspective,
      depth: z
    };
  }

  function draw() {
    if (!width || !height) return;
    context.clearRect(0, 0, width, height);

    context.fillStyle = 'rgb(193, 208, 238)';
    for (const point of dust) {
      context.globalAlpha = point.opacity;
      context.fillRect(point.x * width, point.y * height, point.size, point.size);
    }

    const scale = Math.min(width * .39, height * .61, 630);
    const rotation = angle + Math.sin(phase * .32) * .48;
    const cos = Math.cos(rotation);
    const sin = Math.sin(rotation);
    const sizeMultiplier = width < 620 ? .74 : 1;
    for (const point of particles) {
      const { x, y, depth } = project(point, scale, cos, sin);
      const shimmer = .81 + .19 * Math.cos(point.t * 4 - phase);
      const size = point.size * sizeMultiplier;
      context.globalAlpha = Math.min(1, point.opacity * shimmer * (.9 + depth * .2) + (point.glows ? .14 : 0));
      context.fillStyle = `rgb(${colors[point.color]})`;
      if (point.glows) {
        const radius = size * 6;
        context.drawImage(halos[point.color], x - radius, y - radius, radius * 2, radius * 2);
      }
      context.fillRect(x - size / 2, y - size / 2, size, size);
    }

    context.globalAlpha = 1;
  }

  function animate(now) {
    if (!lastFrame || now - lastFrame >= 32) {
      const seconds = lastFrame ? Math.min(now - lastFrame, 68) / 1000 : 0;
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
