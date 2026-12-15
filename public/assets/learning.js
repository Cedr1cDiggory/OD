/* Browser-local OD learning records. No account or network dependency. */
(function (root) {
  'use strict';
  const KEY = 'tutu-learning-v1', DAY = 86400000;
  const fresh = () => ({version: 1, active: 'child-1', profiles: [{id: 'child-1', name: '小学习家', units: {}}]});
  let data = fresh(), warning = '', unreadable = null;
  try {
    const raw = root.localStorage.getItem(KEY);
    if (raw) {
      unreadable = raw;
      const parsed = JSON.parse(raw);
      if (parsed.version !== 1 || !Array.isArray(parsed.profiles) || !parsed.profiles.length ||
          !parsed.profiles.every(p => typeof p.id === 'string' && typeof p.name === 'string' && p.units && typeof p.units === 'object') ||
          !parsed.profiles.some(p => p.id === parsed.active)) throw new Error('Invalid records');
      data = parsed; unreadable = null;
    }
  } catch (_) { warning = '学习记录无法读取。为保护原记录，本次仅临时保存；请先导出备份。'; }
  const profile = () => data.profiles.find(p => p.id === data.active);
  function save() {
    if (!warning) try { root.localStorage.setItem(KEY, JSON.stringify(data)); }
    catch (_) { warning = '浏览器无法保存记录，本次进度仅临时保留。请导出备份。'; }
    if (root.dispatchEvent) root.dispatchEvent(new Event('od-progress'));
  }
  function unit(id) {
    const p = profile();
    if (!p.units[id] || typeof p.units[id] !== 'object') p.units[id] = {};
    const u = p.units[id];
    if (!Number.isInteger(u.step) || u.step < 0 || u.step > 6) u.step = 0;
    if (!Array.isArray(u.done)) u.done = [];
    u.done = [...new Set(u.done.filter(n => Number.isInteger(n) && n >= 0 && n < 7))];
    for (const k of ['items', 'placements', 'scores']) if (!u[k] || typeof u[k] !== 'object' || Array.isArray(u[k])) u[k] = {};
    return u;
  }
  function record(id, item, correct, now = Date.now()) {
    const u = unit(id), old = u.items[item] || {};
    // Repeated checks/revealed answers cannot extend the review interval in the same sitting.
    const separate = !old.last || now - old.last >= 20 * 60000;
    const streak = correct ? (Number(old.streak) || 0) + (separate ? 1 : 0) : 0;
    const due = correct ? (separate ? now + DAY * [1, 3, 7, 14][Math.min(Math.max(streak - 1, 0), 3)] : old.due) : now;
    u.items[item] = {streak, due: Number(due) || now + DAY, last: now,
      wrong: correct ? (separate ? false : !!old.wrong) : true,
      attempts: (Number(old.attempts) || 0) + 1};
    save();
  }
  const due = (id, now = Date.now()) => Object.keys(unit(id).items).filter(k => {
    const item = unit(id).items[k]; return item && (item.wrong || item.due <= now);
  });
  const api = root.ODLearning = {profile, unit, save, record, due,
    profiles: () => data.profiles, warning: () => warning,
    select(id) { if (data.profiles.some(p => p.id === id)) { data.active = id; save(); } },
    add(name) { name = String(name).trim().slice(0, 16); if (!name || data.profiles.length >= 8) return false;
      const id = 'child-' + Date.now() + '-' + Math.random().toString(36).slice(2, 7);
      data.profiles.push({id, name, units: {}}); data.active = id; save(); return true; },
    export() { return unreadable === null ? JSON.stringify(data, null, 2) : unreadable; }
  };
  if (!root.document) return;
  const el = (tag, text, cls) => { const n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; };
  api.el = el;
  document.querySelectorAll('[data-learning-panel]').forEach(panel => {
    const prefix = panel.dataset.prefix || '', onUnit = panel.dataset.learningPanel === 'unit';
    panel.classList.add('learn-panel');
    const label = el('label', '学习档案 '), select = el('select'); select.setAttribute('aria-label', '选择学习档案');
    data.profiles.forEach(p => {const o = el('option', p.name); o.value = p.id; select.append(o);});
    select.value = data.active; label.append(select);
    select.onchange = () => { api.select(select.value); location.reload(); };
    const manage = el('details'), summary = el('summary', '管理档案'); manage.append(summary);
    const input = el('input'); input.placeholder = '孩子的昵称'; input.maxLength = 16; input.setAttribute('aria-label', '新档案昵称');
    const add = el('button', '添加档案'); add.type = 'button';
    const error = el('p'); error.setAttribute('role', 'status');
    add.onclick = () => { if (api.add(input.value)) location.reload(); else error.textContent = '请输入昵称，最多保存 8 个档案。'; };
    const backup = el('button', '导出学习记录'); backup.type = 'button'; backup.onclick = () => {
      const blob = new Blob([api.export()], {type: 'application/json'}), url = URL.createObjectURL(blob), a = el('a');
      a.href = url; a.download = 'tutu-learning-backup.json'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    };
    manage.append(input, add, backup, error);
    const bar = el('div', '', 'learn-profile'); bar.append(label, manage); panel.append(bar);
    const body = el('div', '', 'learn-dashboard'); panel.append(body);
    const note = el('p', '', 'learn-note'); panel.append(note);
    function render() {
      const u = unit('od1-unit-12'), started = !!u.started, count = due('od1-unit-12').length;
      note.textContent = warning || '记录只保存在当前浏览器；换设备不会同步。共享 iPad 请切换档案。进度试点：OD1 Unit 12。';
      if (onUnit) return;
      body.replaceChildren();
      const title = el('h2', started ? '欢迎回来，' + profile().name : '今天，学一点新东西');
      const desc = el('p', started ? 'OD1 · Unit 12 — Wants and Needs' : '从课程开始，也可以体验 Unit 12 的进度与复习功能。');
      const row = el('div', '', 'learn-actions');
      const start = el('a', started ? '继续学习 →' : '开始试点课 →', 'learn-primary');
      start.href = prefix + 'units/od1/unit-12/';
      const review = el('a', count ? '复习 ' + count + ' 道题' : '浏览全部课程', 'learn-secondary');
      review.href = count ? prefix + 'units/od1/unit-12/?review=1' : prefix + 'index.html#levels';
      row.append(start, review);
      const progress = el('progress'); progress.max = 7; progress.value = u.done.length; progress.setAttribute('aria-label', '单元活动完成度');
      body.append(title, desc, row, progress, el('p', started ? '已完成 ' + u.done.length + ' / 7 个活动 · 完成不等于掌握' : '每次一点点，学过的内容下次接着练。', 'learn-note'));
    }
    render(); root.addEventListener('od-progress', render);
  });
  const card = document.querySelector('[data-unit-progress="od1-unit-12"]');
  if (card) {
    const u = unit('od1-unit-12'), badge = el('span', !u.started ? '未开始 · 进度试点' : u.done.length === 7 ? '活动已完成 · 可复习' : '学习中 · ' + u.done.length + '/7', 'learn-badge');
    card.append(badge);
  }
  root.addEventListener('storage', event => { if (event.key === KEY) location.reload(); });
})(typeof window === 'undefined' ? globalThis : window);
