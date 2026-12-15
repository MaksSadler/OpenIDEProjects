(() => {
  "use strict";

  const EMOTION_RU = {
    joy: "радость",
    trust: "доверие",
    anticipation: "предвкушение",
    surprise: "удивление",
    fear: "тревога",
    sadness: "грусть",
    disgust: "отвращение",
    anger: "злость",
  };

  const els = {
    messages: document.getElementById("messages"),
    typing: document.getElementById("typing"),
    composer: document.getElementById("composer"),
    input: document.getElementById("input"),
    send: document.getElementById("send"),
    connection: document.getElementById("connection"),
    connText: document.querySelector(".connection-text"),
    charName: document.getElementById("char-name"),
    avatar: document.getElementById("avatar"),
    avatarWrap: document.getElementById("avatar-wrap"),
    occupation: document.getElementById("char-occupation"),
    moodLabel: document.getElementById("mood-label"),
    valenceFill: document.getElementById("valence-fill"),
    valenceNote: document.getElementById("valence-note"),
    arousalFill: document.getElementById("arousal-fill"),
    arousalNote: document.getElementById("arousal-note"),
    energyFill: document.getElementById("energy-fill"),
    energyNote: document.getElementById("energy-note"),
    connectionFill: document.getElementById("connection-fill"),
    connectionNote: document.getElementById("connection-note"),
    chips: document.getElementById("emotion-chips"),
    goals: document.getElementById("goals"),
    stats: document.getElementById("stats"),
    adaptSummary: document.getElementById("adapt-summary"),
    adaptEvents: document.getElementById("adapt-events"),
    resetAdapt: document.getElementById("reset-adapt"),
  };

  let ws = null;
  let reconnectDelay = 1200;
  let pending = false;
  let hasMessages = false;
  let characterLoaded = false;

  // ------------------------------------------------------------- connection
  function setConnection(state, text) {
    els.connection.dataset.state = state;
    els.connText.textContent = text;
  }

  function connect() {
    const proto = location.protocol === "https:" ? "wss:" : "ws:";
    ws = new WebSocket(`${proto}//${location.host}/ws`);

    ws.onopen = () => {
      reconnectDelay = 1200;
      setConnection("online", "на связи");
    };

    ws.onmessage = (event) => {
      let payload;
      try {
        payload = JSON.parse(event.data);
      } catch {
        return;
      }
      handle(payload);
    };

    ws.onclose = () => {
      setConnection("offline", "переподключаюсь…");
      pending = false;
      setTyping(false);
      updateSendState();
      setTimeout(connect, reconnectDelay);
      reconnectDelay = Math.min(6000, reconnectDelay * 1.5);
    };

    ws.onerror = () => {
      try { ws.close(); } catch { /* noop */ }
    };
  }

  function handle(payload) {
    switch (payload.type) {
      case "init":
        applyState(payload.state);
        showGreeting(payload.state);
        break;
      case "state":
        applyState(payload.state);
        break;
      case "typing":
        setTyping(Boolean(payload.on));
        break;
      case "message":
        pending = false;
        setTyping(false);
        updateSendState();
        appendMessage(payload);
        break;
      case "error":
        pending = false;
        updateSendState();
        appendNotice(payload.message || "Что-то пошло не так");
        break;
      default:
        break;
    }
  }

  async function loadCharacterCard() {
    if (characterLoaded) return;
    try {
      const res = await fetch("/api/character");
      if (!res.ok) return;
      const card = await res.json();
      characterLoaded = true;
      if (card.occupation) els.occupation.textContent = card.occupation;
      if (card.name) {
        els.charName.textContent = card.name;
        els.avatar.textContent = card.name.trim().charAt(0).toUpperCase();
        document.title = `${card.name} — живой собеседник`;
      }
    } catch { /* необязательно */ }
  }

  // ------------------------------------------------------------ state render
  function applyState(snapshot) {
    if (!snapshot) return;
    const st = snapshot.state || {};
    const ch = snapshot.character || {};

    if (ch.name) {
      els.charName.textContent = ch.name;
      els.avatar.textContent = ch.name.trim().charAt(0).toUpperCase();
    }
    loadCharacterCard();

    els.moodLabel.textContent = st.mood_label || "…";

    const valencePct = Math.max(0, Math.min(100, ((st.valence ?? 0) + 1) / 2 * 100));
    els.valenceFill.style.width = `${valencePct}%`;
    els.valenceNote.textContent = formatSigned(st.valence);

    const arousal = st.arousal ?? 0;
    els.arousalFill.style.width = `${Math.round(arousal * 100)}%`;
    els.arousalNote.textContent = arousal > 0.62 ? "на взводе" : arousal < 0.35 ? "спокойно" : "ровно";

    const energy = st.energy ?? 0;
    els.energyFill.style.width = `${Math.round(energy * 100)}%`;
    els.energyNote.textContent = energy > 0.65 ? "бодрая" : energy < 0.35 ? "устала" : "средне";

    const needs = st.needs || {};
    const conn = needs.connection ?? 0;
    els.connectionFill.style.width = `${Math.round(conn * 100)}%`;
    els.connectionNote.textContent = conn > 0.8 ? "очень скучает" : conn > 0.55 ? "скучает" : conn > 0.3 ? "ровно" : "хватает";

    // «Сердцебиение» аватара: чем выше возбуждение, тем чаще.
    const beat = Math.max(1.6, 4.2 - arousal * 2.6);
    els.avatarWrap.style.setProperty("--beat", `${beat.toFixed(2)}s`);

    renderChips(st.emotions || {});
    renderGoals(snapshot.goals || []);
    renderStats(snapshot.stats || {});
    renderAdaptation(snapshot.adaptation);
  }

  function fmtNum(v) {
    const n = Number(v);
    if (!Number.isFinite(n)) return String(v);
    return String(Math.round(n * 1000) / 1000);
  }

  function formatAdaptValue(v) {
    if (v === null || v === undefined || v === "") return "—";
    if (typeof v === "boolean") return v ? "вкл" : "выкл";
    if (typeof v === "number") return fmtNum(v);
    if (typeof v === "string") return v;
    if (typeof v === "object") {
      if ("relevance" in v) {
        return `релевантность ${fmtNum(v.relevance)} · свежесть ${fmtNum(v.recency)} · значимость ${fmtNum(v.salience)} · конгруэнтность ${fmtNum(v.congruence)}`;
      }
      if ("probability" in v) {
        return `вероятность ${fmtNum(v.probability)} · cooldown ×${fmtNum(v.cooldown_scale)}${v.enabled === false ? " · выкл" : ""}`;
      }
      return Object.entries(v).map(([k, val]) => `${k}: ${fmtNum(val)}`).join(" · ");
    }
    return String(v);
  }

  function renderAdaptation(adapt) {
    if (!adapt) return;
    const st = adapt.style || {};
    const tr = adapt.triggers || {};
    els.adaptSummary.innerHTML =
      `ответы ≈ <b>${fmtNum(st.target_length)}</b> симв. · эмодзи <b>${Math.round((st.emoji_rate || 0) * 100)}%</b>` +
      ` · вопросы <b>${Math.round((st.question_rate || 0) * 100)}%</b>` +
      ` · инициатива <b>${tr.enabled === false ? "выкл" : "вкл"}</b>`;

    els.adaptEvents.innerHTML = "";
    for (const ev of adapt.events || []) {
      const li = document.createElement("li");

      const label = document.createElement("div");
      label.className = "adapt-label";
      label.textContent = ev.target ? `${ev.label} · ${ev.target}` : ev.label;

      const change = document.createElement("div");
      change.className = "adapt-change";
      change.textContent = formatAdaptValue(ev.before);
      const arrow = document.createElement("span");
      arrow.className = "arrow";
      arrow.textContent = " → ";
      change.append(arrow, document.createTextNode(formatAdaptValue(ev.after)));
      li.append(label, change);

      if (ev.evidence) {
        const evidence = document.createElement("div");
        evidence.className = "adapt-evidence";
        evidence.textContent = `«${ev.evidence}»`;
        li.appendChild(evidence);
      }
      els.adaptEvents.appendChild(li);
    }
  }

  async function resetAdaptation() {
    els.resetAdapt.disabled = true;
    try {
      const res = await fetch("/api/adaptation/reset", { method: "POST" });
      if (res.ok) {
        const data = await res.json();
        if (data.state) {
          applyState(data.state);
          renderAdaptation(data.state.adaptation);
        }
        appendNotice("адаптация сброшена к начальным параметрам");
      }
    } catch {
      appendNotice("не удалось сбросить адаптацию — попробуй ещё раз");
    } finally {
      els.resetAdapt.disabled = false;
    }
  }

  function formatSigned(v) {
    if (v === undefined || v === null) return "—";
    const n = Number(v);
    const sign = n > 0 ? "+" : n < 0 ? "−" : "";
    return `${sign}${Math.abs(n).toFixed(2)}`;
  }

  function renderChips(emotions) {
    const entries = Object.entries(emotions)
      .filter(([, v]) => v >= 0.04)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 4);
    els.chips.innerHTML = "";
    for (const [name, value] of entries) {
      const chip = document.createElement("span");
      chip.className = "chip";
      chip.textContent = EMOTION_RU[name] || name;
      chip.title = `интенсивность ${Number(value).toFixed(2)}`;
      els.chips.appendChild(chip);
    }
  }

  function renderGoals(goals) {
    els.goals.innerHTML = "";
    for (const goal of goals) {
      const li = document.createElement("li");
      const title = document.createElement("div");
      title.className = "goal-title";
      title.textContent = goal.title;

      const meta = document.createElement("div");
      meta.className = "goal-meta";
      const track = document.createElement("div");
      track.className = "goal-track";
      const fill = document.createElement("div");
      fill.className = "goal-fill";
      fill.style.width = `${Math.round((goal.progress || 0) * 100)}%`;
      track.appendChild(fill);
      const pct = document.createElement("span");
      pct.className = "goal-pct";
      pct.textContent = `${Math.round((goal.progress || 0) * 100)}%`;

      meta.append(track, pct);
      li.append(title, meta);
      els.goals.appendChild(li);
    }
  }

  function renderStats(stats) {
    const parts = [];
    if (stats.facts !== undefined) parts.push(`фактов: ${stats.facts}`);
    if (stats.episodes !== undefined) parts.push(`эпизодов: ${stats.episodes}`);
    els.stats.textContent = parts.join(" · ") || "—";
  }

  // ---------------------------------------------------------------- messages
  function nearBottom() {
    const m = els.messages;
    return m.scrollHeight - m.scrollTop - m.clientHeight < 140;
  }

  function scrollToBottom(force = false) {
    if (!force && !nearBottom()) return;
    requestAnimationFrame(() => {
      els.messages.scrollTop = els.messages.scrollHeight;
    });
  }

  function formatTime(ts) {
    const date = ts ? new Date(ts * 1000) : new Date();
    return date.toLocaleTimeString("ru-RU", { hour: "2-digit", minute: "2-digit" });
  }

  function showGreeting(snapshot) {
    if (hasMessages) return;
    const greeting = snapshot?.character?.greeting;
    if (greeting) {
      const div = document.createElement("div");
      div.className = "intro";
      div.textContent = greeting;
      els.messages.appendChild(div);
    }
    const divider = document.createElement("div");
    divider.className = "day-divider";
    divider.textContent = "сегодня";
    els.messages.appendChild(div);
    scrollToBottom(true);
  }

  function appendMessage(msg) {
    hasMessages = true;
    const wrap = document.createElement("div");
    wrap.className = `message ${msg.role === "user" ? "user" : "character"}`;

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = msg.text;

    const meta = document.createElement("div");
    meta.className = "message-meta";
    const time = document.createElement("span");
    time.textContent = formatTime(msg.ts);
    meta.appendChild(time);

    if (msg.proactive) {
      const badge = document.createElement("span");
      badge.className = "initiative";
      badge.textContent = "написала сама";
      meta.appendChild(badge);
    }

    wrap.append(bubble, meta);
    els.messages.appendChild(wrap);
    scrollToBottom();
  }

  function appendNotice(text) {
    const div = document.createElement("div");
    div.className = "day-divider";
    div.textContent = text;
    els.messages.appendChild(div);
    scrollToBottom();
  }

  function setTyping(on) {
    els.typing.hidden = !on;
    if (on) scrollToBottom();
  }

  // ----------------------------------------------------------------- composer
  function autoGrow() {
    els.input.style.height = "auto";
    els.input.style.height = `${Math.min(160, els.input.scrollHeight)}px`;
  }

  function updateSendState() {
    els.send.disabled = pending || !els.input.value.trim();
  }

  function sendMessage() {
    const text = els.input.value.trim();
    if (!text || pending) return;
    if (!ws || ws.readyState !== WebSocket.OPEN) {
      appendNotice("Нет соединения — подожди секунду, я переподключаюсь");
      return;
    }
    pending = true;
    updateSendState();

    hasMessages = true;
    appendMessage({ role: "user", text, ts: Date.now() / 1000 });
    ws.send(JSON.stringify({ type: "message", text }));
    els.input.value = "";
    autoGrow();
    els.input.focus();
  }

  els.composer.addEventListener("submit", (event) => {
    event.preventDefault();
    sendMessage();
  });

  els.input.addEventListener("input", () => {
    autoGrow();
    updateSendState();
  });

  els.input.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      sendMessage();
    }
  });

  // Периодически обновляем состояние, даже если тикер молчит.
  setInterval(() => {
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: "refresh" }));
    }
  }, 15000);

  els.resetAdapt.addEventListener("click", resetAdaptation);

  updateSendState();
  connect();
})();
