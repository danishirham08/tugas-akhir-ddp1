// Tunggu sampai jembatan Python (pywebview.api) siap digunakan
window.addEventListener('pywebviewready', async () => {
  await loadPriorities();
  await updateMediaPlayer();
  setInterval(updateMediaPlayer, 1000);

  setTimeout(() => {
    if (!isHovered) {
      setCompactMode(true);
    }
  }, 2000);
});

window.addEventListener('keydown', (e) => {
  if (e.key === 'F5' || (e.ctrlKey && e.key.toLowerCase() === 'r')) {
    e.preventDefault();
    location.reload();
  }
});

async function loadPriorities() {
  const tasks = await window.pywebview.api.get_priorities();
  const listEl = document.getElementById('task-list');
  listEl.innerHTML = '';

  tasks.forEach((task) => {
    const li = document.createElement('li');
    li.className = 'task-item';
    li.innerHTML = `
      <div>
        <div class="task-title">${task.title}</div>
        <div class="task-meta">${task.course}</div>
      </div>
      <span class="badge">${task.est}m</span>
    `;
    listEl.appendChild(li);
  });
}

// Tombol kontrol overlay
document.getElementById('btn-close').addEventListener('click', () => {
  window.pywebview.api.close_app();
});

// Logika dasar Timer Pomodoro
let secondsLeft = 25 * 60;
let timerInterval = null;

function updateTimerDisplay() {
  const mins = String(Math.floor(secondsLeft / 60)).padStart(2, '0');
  const secs = String(secondsLeft % 60).padStart(2, '0');
  document.getElementById('timer').textContent = `${mins}:${secs}`;
}

document.getElementById('btn-start').addEventListener('click', (e) => {
  if (timerInterval) {
    clearInterval(timerInterval);
    timerInterval = null;
    e.target.textContent = 'Lanjut';
    return;
  }

  e.target.textContent = 'Jeda';
  timerInterval = setInterval(() => {
    if (secondsLeft > 0) {
      secondsLeft--;
      updateTimerDisplay();
    } else {
      clearInterval(timerInterval);
      timerInterval = null;
      window.pywebview.api.save_pomodoro_session(1, 25);
    }
  }, 1000);
});

document.getElementById('btn-reset').addEventListener('click', () => {
  clearInterval(timerInterval);
  timerInterval = null;
  secondsLeft = 25 * 60;
  updateTimerDisplay();
  document.getElementById('btn-start').textContent = 'Mulai Fokus';
});

// function music card

function formatMediaTime(seconds) {
  if (!seconds || seconds <= 0) return '00:00';
  const mins = Math.floor(seconds / 60);
  const secs = Math.floor(seconds % 60);
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

async function updateMediaPlayer() {
  const data = await window.pywebview.api.get_now_playing();
  const titleEl = document.getElementById('media-title');
  const artistEl = document.getElementById('media-artist');
  const coverEl = document.getElementById('media-cover');
  const iconEl = document.getElementById('track-icon');
  const iconPlay = document.getElementById('icon-play');
  const iconPause = document.getElementById('icon-pause');
  const progressEl = document.getElementById('media-progress');
  const currentEl = document.getElementById('media-current');
  const durationEl = document.getElementById('media-duration');

  if (!data || !data.active) {
    titleEl.textContent = 'Tidak ada media';
    artistEl.textContent = 'Spotify / Browser';
    coverEl.classList.add('hidden');
    iconEl.classList.remove('hidden');
    iconPlay.classList.remove('hidden');
    iconPause.classList.add('hidden');
    progressEl.style.width = '0%';
    currentEl.textContent = '00:00';
    durationEl.textContent = '--:--';
    return;
  }

  titleEl.textContent = data.title;
  artistEl.textContent = data.artist;

  // Toggle ikon Play / Pause
  iconPlay.classList.toggle('hidden', data.is_playing);
  iconPause.classList.toggle('hidden', !data.is_playing);

  // Tampilkan cover album jika ada, atau fallback ke ikon nada merah
  if (data.thumbnail) {
    coverEl.src = data.thumbnail;
    coverEl.classList.remove('hidden');
    iconEl.classList.add('hidden');
  } else {
    coverEl.classList.add('hidden');
    iconEl.classList.remove('hidden');
  }

  // Update progress bar & durasi
  if (data.duration > 0) {
    const percent = Math.min(100, (data.position / data.duration) * 100);
    progressEl.style.width = `${percent}%`;
    currentEl.textContent = formatMediaTime(data.position);
    durationEl.textContent = formatMediaTime(data.duration);
  } else {
    progressEl.style.width = '0%';
    currentEl.textContent = '00:00';
    durationEl.textContent = '--:--';
  }
}

document.getElementById('btn-play').addEventListener('click', async () => {
  await window.pywebview.api.control_media('toggle');
  setTimeout(updateMediaPlayer, 250);
});

document.getElementById('btn-next').addEventListener('click', async () => {
  await window.pywebview.api.control_media('next');
  setTimeout(updateMediaPlayer, 350);
});

// compact mode toggle
let collapseTimer = null;
let isHovered = false;

async function setCompactMode(compact) {
  const card = document.querySelector('.overlay-card');
  if (!card || !window.pywebview) return;

  if (compact) {
    // Sembunyikan elemen dulu baru kecilkan window agar scrollbar tidak berkedip
    card.classList.add('compact');
    await window.pywebview.api.set_compact_mode(true);
  } else {
    // Besarkan window dulu baru tampilkan seluruh elemen
    await window.pywebview.api.set_compact_mode(false);
    card.classList.remove('compact');
  }
}

// Kursor masuk ke area aplikasi -> tampilkan penuh

document.documentElement.addEventListener('mouseenter', () => {
  isHovered = true;
  clearTimeout(collapseTimer);
  setCompactMode(false);
});

document.documentElement.addEventListener('mouseleave', () => {
  isHovered = false;
  clearTimeout(collapseTimer);
  collapseTimer = setTimeout(() => {
    if (!isHovered) {
      setCompactMode(true);
    }
  }, 350);
});