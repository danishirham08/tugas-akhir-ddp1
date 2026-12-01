// Tunggu sampai jembatan Python (pywebview.api) siap digunakan
window.addEventListener('pywebviewready', async () => {
  await loadPriorities();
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