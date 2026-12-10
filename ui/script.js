// ==========================================
// STATE GLOBAL
// ==========================================
let isAddViewOpen = false;
let isHovered = false;
let collapseTimer = null;

// State Pomodoro (25 menit)
const DEFAULT_FOCUS_SECONDS = 25 * 60;
let remainingSeconds = DEFAULT_FOCUS_SECONDS;
let isPomodoroRunning = false;

// ==========================================
// UTILITAS
// ==========================================
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text ?? '';
  return div.innerHTML;
}

function formatTime(totalSeconds) {
  const mins = Math.floor(totalSeconds / 60);
  const secs = totalSeconds % 60;
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

function formatMediaTime(seconds) {
  if (!seconds || seconds <= 0) return '00:00';
  return formatTime(Math.floor(seconds));
}

// ==========================================
//  MODE COMPACT
// ==========================================
document.getElementById('btn-close').addEventListener('click', () => {
  if (window.pywebview) {
    window.pywebview.api.close_app();
  }
});

window.addEventListener('keydown', (e) => {
  if (e.key === 'F5' || (e.ctrlKey && e.key.toLowerCase() === 'r')) {
    e.preventDefault();
    location.reload();
  }
});

async function setCompactMode(compact) {
  const card = document.querySelector('.overlay-card');
  if (!card || !window.pywebview) return;

  if (compact) {
    if (isAddViewOpen) return;
    card.classList.add('compact');
    await window.pywebview.api.set_compact_mode(true);
  } else {
    await window.pywebview.api.set_compact_mode(false);
    card.classList.remove('compact');
  }
}

document.documentElement.addEventListener('mouseenter', () => {
  isHovered = true;
  clearTimeout(collapseTimer);
  setCompactMode(false);
});

document.documentElement.addEventListener('mouseleave', () => {
  isHovered = false;
  clearTimeout(collapseTimer);
  collapseTimer = setTimeout(() => {
    if (!isHovered && !isAddViewOpen) {
      setCompactMode(true);
    }
  }, 350);
});

// ==========================================
// TIMER POMODORO
// ==========================================
const timerDisplay = document.getElementById('timer');
const btnStart = document.getElementById('btn-start');
const btnReset = document.getElementById('btn-reset');
const btnMode = document.getElementById('btn-mode');
const modeBadge = document.getElementById('pomodoro-mode-badge');
const taskSelect = document.getElementById('pomodoro-task-select');

let pomodoroInterval = null;

function renderPomodoroState(state) {
  if (!state) return;

  timerDisplay.textContent = formatTime(state.second_left);

  const isFocus = state.mode === 'Focus';
  modeBadge.textContent = state.mode;
  modeBadge.classList.toggle('focus', isFocus);
  modeBadge.classList.toggle('break', !isFocus);
  btnMode.textContent = isFocus ? '⇄ Break' : '⇄ Focus';

  if (state.still_working) {
    btnStart.textContent = 'Jeda';
  } else {
    const fullSec = (isFocus ? state.focus_duration : state.break_duration) * 60;
    btnStart.textContent =
      state.second_left < fullSec ? 'Lanjut' : isFocus ? 'Mulai Fokus' : 'Mulai Break';
  }
}

function stopLocalTick() {
  if (pomodoroInterval) {
    clearInterval(pomodoroInterval);
    pomodoroInterval = null;
  }
}

function startLocalTick() {
  stopLocalTick();
  pomodoroInterval = setInterval(async () => {
    if (!window.pywebview) return;
    const selectedTaskId = taskSelect ? taskSelect.value : null;
    const state = await window.pywebview.api.pomodoro_tick(selectedTaskId || null);
    renderPomodoroState(state);

    if (state.completed) {
      stopLocalTick();
      await loadPriorities();
    }
  }, 1000);
}

btnStart.addEventListener('click', async () => {
  if (!window.pywebview) return;
  const current = await window.pywebview.api.get_pomodoro_state();

  if (current.still_working) {
    const state = await window.pywebview.api.pomodoro_pause();
    stopLocalTick();
    renderPomodoroState(state);
  } else {
    const state = await window.pywebview.api.pomodoro_start();
    renderPomodoroState(state);
    startLocalTick();
  }
});

btnReset.addEventListener('click', async () => {
  if (!window.pywebview) return;
  stopLocalTick();
  const state = await window.pywebview.api.pomodoro_reset();
  renderPomodoroState(state);
});

btnMode.addEventListener('click', async () => {
  if (!window.pywebview) return;
  stopLocalTick();
  const state = await window.pywebview.api.pomodoro_change_mode();
  renderPomodoroState(state);
});

// ==========================================
// MEDIA PLAYER
// ==========================================
async function updateMediaPlayer() {
  if (!window.pywebview) return;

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

  iconPlay.classList.toggle('hidden', data.is_playing);
  iconPause.classList.toggle('hidden', !data.is_playing);

  if (data.thumbnail) {
    coverEl.src = data.thumbnail;
    coverEl.classList.remove('hidden');
    iconEl.classList.add('hidden');
  } else {
    coverEl.classList.add('hidden');
    iconEl.classList.remove('hidden');
  }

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

// ==========================================
// CRUD
// ==========================================
async function loadPriorities() {
  if (!window.pywebview) return;

  const tasks = await window.pywebview.api.get_all_tasks();
  const listEl = document.getElementById('task-list');
  const headingEl = document.getElementById('task-heading');
  listEl.innerHTML = '';

  const safeTasks = Array.isArray(tasks) ? tasks : [];

  // Sinkronkan dropdown tugas pada widget Pomodoro
  if (taskSelect) {
    const prevSelected = taskSelect.value;
    taskSelect.innerHTML = '<option value="">Fokus Umum (Tanpa Tugas)</option>';
    safeTasks.forEach((t) => {
      const opt = document.createElement('option');
      opt.value = t.id;
      opt.textContent = t.judul;
      taskSelect.appendChild(opt);
    });
    if (safeTasks.some((t) => t.id === prevSelected)) {
      taskSelect.value = prevSelected;
    }
  }

  const totalTasks = safeTasks.length;
  headingEl.textContent = `${totalTasks} PRIORITAS HARI INI`;

  if (totalTasks === 0) {
    listEl.innerHTML = `<li class="empty-state">Belum ada tugas. Klik tombol + di bawah untuk menambah.</li>`;
    return;
  }

  safeTasks.forEach((task) => {
    const totalSub = Array.isArray(task.subtugas) ? task.subtugas.length : 0;
    const doneSub = totalSub > 0
      ? task.subtugas.filter((s) => s.status === 'Done').length
      : 0;

    const namaMatkul = task.matkul || task.mata_kuliah || 'Umum';
    const subInfo = totalSub > 0 ? ` • ${doneSub}/${totalSub} subtugas` : '';
    const deadlineInfo = task.deadline_akhir ? ` • DL ${task.deadline_akhir}` : '';

    const li = document.createElement('li');
    li.className = 'task-item';
    li.innerHTML = `
      <div style="min-width: 0; flex: 1;">
        <div class="task-title">${escapeHtml(task.judul)}</div>
        <div class="task-meta">${escapeHtml(namaMatkul)}${escapeHtml(deadlineInfo)}${escapeHtml(subInfo)}</div>
      </div>
      <div class="task-right">
        <span class="badge">${task.estimasi_menit}m</span>
        <button class="btn-delete-task" data-id="${escapeHtml(task.id)}" title="Hapus Tugas">✕</button>
      </div>
    `;
    listEl.appendChild(li);
  });

  document.querySelectorAll('.btn-delete-task').forEach((btn) => {
    btn.addEventListener('click', async (e) => {
      e.stopPropagation();
      const taskId = btn.getAttribute('data-id');
      await window.pywebview.api.delete_task(taskId);
      await loadPriorities();
    });
  });
}

function showFormError(msg) {
  const errEl = document.getElementById('form-error');
  if (errEl) {
    errEl.textContent = msg;
    errEl.classList.remove('hidden');
  } else {
    alert(msg);
  }
}

function clearFormError() {
  const errEl = document.getElementById('form-error');
  if (errEl) {
    errEl.textContent = '';
    errEl.classList.add('hidden');
  }
}

function resetEstHint() {
  const hintEl = document.getElementById('est-hint');
  if (hintEl) {
    hintEl.textContent = '';
    hintEl.classList.add('hidden');
  }
}

function openAddTaskView() {
  isAddViewOpen = true;
  clearTimeout(collapseTimer);
  setCompactMode(false);
  clearFormError();
  resetEstHint();

  document.getElementById('view-main').classList.add('hidden');
  document.getElementById('view-add').classList.remove('hidden');

  const card = document.querySelector('.overlay-card');
  if (card) card.scrollTop = 0;

  const deadlineInput = document.getElementById('input-deadline');
  if (!deadlineInput.value) {
    deadlineInput.value = new Date().toISOString().split('T')[0];
  }

  document.getElementById('input-judul').focus();
}

function closeAddTaskView() {
  isAddViewOpen = false;
  clearFormError();
  resetEstHint();
  document.getElementById('form-add-task').reset();
  document.getElementById('subtask-inputs').innerHTML = '';
  document.getElementById('view-add').classList.add('hidden');
  document.getElementById('view-main').classList.remove('hidden');
}

document.getElementById('btn-add').addEventListener('click', openAddTaskView);
document.getElementById('btn-back').addEventListener('click', closeAddTaskView);
document.getElementById('btn-cancel-add').addEventListener('click', closeAddTaskView);

document.getElementById('btn-add-subtask').addEventListener('click', () => {
  const container = document.getElementById('subtask-inputs');
  const row = document.createElement('div');
  row.className = 'subtask-input-row';
  row.innerHTML = `
    <input type="text" class="form-input subtask-field" placeholder="Nama subtugas..." />
    <button type="button" class="btn-remove-sub" title="Hapus">✕</button>
  `;
  row.querySelector('.btn-remove-sub').addEventListener('click', () => row.remove());
  container.appendChild(row);
  row.querySelector('input').focus();
});

document.getElementById('form-add-task').addEventListener('submit', async (e) => {
  e.preventDefault();
  clearFormError();

  const judul = document.getElementById('input-judul').value.trim();
  const matkul = document.getElementById('input-matkul').value.trim();
  const deadline = document.getElementById('input-deadline').value;
  const estimasi = parseInt(document.getElementById('input-estimasi').value, 10);

  if (!judul || !matkul || !deadline || isNaN(estimasi) || estimasi < 1) {
    showFormError('Lengkapi judul, mata kuliah, deadline, dan estimasi menit.');
    return;
  }

  const saveBtn =
    document.getElementById('btn-save-task') ||
    document.querySelector('#form-add-task button[type="submit"]');

  if (saveBtn) {
    saveBtn.disabled = true;
    saveBtn.textContent = 'Menyimpan...';
  }

  try {
    const subtugasList = Array.from(document.querySelectorAll('.subtask-field'))
      .map((input) => input.value.trim())
      .filter((val) => val !== '')
      .map((val) => ({
        judul: val,
        estimasi_menit: 30,
      }));

    const payload = {
      judul: judul,
      matkul: matkul,
      deadline_akhir: deadline,
      estimasi_menit: estimasi,
      subtugas: subtugasList,
    };

    await window.pywebview.api.add_new_task(payload);
    closeAddTaskView();
    await loadPriorities();
  } catch (err) {
    console.error('Gagal menyimpan tugas:', err);
    showFormError(`Gagal menyimpan: ${err.message || err}`);
  } finally {
    if (saveBtn) {
      saveBtn.disabled = false;
      saveBtn.textContent = 'Simpan Tugas';
    }
  }
});

document.getElementById('btn-auto-est').addEventListener('click', async () => {
  if (!window.pywebview || !window.pywebview.api.get_realistic_estimate) return;

  const matkul = document.getElementById('input-matkul').value.trim();
  const estInput = document.getElementById('input-estimasi');
  const hintEl = document.getElementById('est-hint');
  const currentVal = parseInt(estInput.value, 10) || 25;

  const res = await window.pywebview.api.get_realistic_estimate(matkul, currentVal);
  if (!res) return;

  estInput.value = res.minutes;
  if (hintEl) {
    hintEl.textContent =
      res.source === 'history'
        ? `Saran ${res.minutes}m (rata-rata ${res.count} sesi + ${res.buffer}% buffer)`
        : `Saran ${res.minutes}m (input ${currentVal}m + ${res.buffer}% buffer)`;
    hintEl.classList.remove('hidden');
  }
});

// ==========================================
// INISIALISASI PYWEBVIEW
// ==========================================
window.addEventListener('pywebviewready', async () => {
  const initialPomodoro = await window.pywebview.api.get_pomodoro_state();
  renderPomodoroState(initialPomodoro);
  if (initialPomodoro && initialPomodoro.still_working) {
    startLocalTick();
  }

  await loadPriorities();
  await updateMediaPlayer();
  setInterval(updateMediaPlayer, 1000);

  setTimeout(() => {
    if (!isHovered && !isAddViewOpen) {
      setCompactMode(true);
    }
  }, 2000);
});