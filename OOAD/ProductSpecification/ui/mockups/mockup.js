(() => {
  const screens = [...document.querySelectorAll(".screen")];
  const chips = [...document.querySelectorAll(".flow-nav .chip")];
  const keysHelp = document.getElementById("keys-help");

  const assets = {
    player: loadImage("assets/ship-lime.png"),
    enemy: loadImage("assets/ship-rust.png"),
  };

  function loadImage(src) {
    const img = new Image();
    img.src = src;
    return img;
  }

  function whenReady(cb) {
    const list = Object.values(assets);
    let left = list.length;
    const done = () => {
      left -= 1;
      if (left <= 0) cb();
    };
    list.forEach((img) => {
      if (img.complete && img.naturalWidth) done();
      else {
        img.onload = done;
        img.onerror = done;
      }
    });
  }

  // Sprites face +X (right).
  const state = {
    you: { x: 280, y: 400, a: 0, sprite: "player", scale: 0.28 },
    enemies: [
      { x: 780, y: 200, a: Math.PI + 0.2, sprite: "enemy", scale: 0.24 },
      { x: 980, y: 520, a: Math.PI - 0.3, sprite: "enemy", scale: 0.26, exploding: true },
    ],
    rocks: [
      { x: 520, y: 240, r: 72, seed: 1 },
      { x: 700, y: 560, r: 56, seed: 2 },
      { x: 1050, y: 300, r: 88, seed: 3, cracked: true },
      { x: 180, y: 140, r: 44, seed: 4 },
    ],
    shots: [],
    planets: [
      { x: 1180, y: 680, r: 110, color: "#3d6eaa" },
      { x: 160, y: 600, r: 56, color: "#5a4a8a" },
      { x: 760, y: 90, r: 36, color: "#2a3548" },
    ],
    hp: 72,
    fuel: 48,
    ammo: 80,
  };

  const replayState = {
    you: { x: 300, y: 340, a: 0.3, sprite: "player", scale: 0.28 },
    enemies: [{ x: 720, y: 300, a: Math.PI, sprite: "enemy", scale: 0.24 }],
    rocks: [
      { x: 520, y: 380, r: 64, seed: 5 },
      { x: 860, y: 180, r: 48, seed: 6 },
    ],
    shots: [{ x: 400, y: 320, a: 0.3 }],
    planets: [{ x: 1040, y: 580, r: 96, color: "#3d6eaa" }],
  };

  const keys = {
    up: false,
    down: false,
    left: false,
    right: false,
    shoot: false,
  };
  let shootCooldown = 0;
  let gameLoopId = 0;
  let playing = false;

  function show(id) {
    screens.forEach((s) => s.classList.toggle("active", s.id === id));
    chips.forEach((c) =>
      c.classList.toggle(
        "active",
        c.dataset.go === id ||
          (id === "settings" && c.dataset.go === "login") ||
          (["search", "lobby", "join", "strategy"].includes(id) && c.dataset.go === "hub")
      )
    );

    const inGame = id === "game";
    document.body.classList.toggle("in-game", inGame);
    playing = inGame;

    if (inGame) {
      resizeArena();
      const canvas = document.getElementById("arena");
      canvas?.focus({ preventScroll: true });
      startLoop();
    } else {
      stopLoop();
    }

    if (id === "replay") {
      resizeReplay();
      drawArena(document.getElementById("replay-arena"), replayState);
    }
  }

  document.querySelectorAll("[data-go]").forEach((el) => {
    el.addEventListener("click", () => show(el.dataset.go));
  });

  document.querySelectorAll(".card.selectable").forEach((card) => {
    card.addEventListener("click", () => {
      card.parentElement.querySelectorAll(".card").forEach((c) => c.classList.remove("selected"));
      card.classList.add("selected");
    });
  });

  function resizeArena() {
    const canvas = document.getElementById("arena");
    if (!canvas) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(640, window.innerWidth);
    const h = Math.max(360, window.innerHeight);
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    canvas.style.width = w + "px";
    canvas.style.height = h + "px";
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // keep ship on screen after resize
    state.you.x = Math.min(state.you.x, w - 40);
    state.you.y = Math.min(state.you.y, h - 40);
  }

  function resizeReplay() {
    const canvas = document.getElementById("replay-arena");
    if (!canvas) return;
    canvas.width = 640;
    canvas.height = 480;
  }

  function rand(seed) {
    const x = Math.sin(seed * 9999) * 10000;
    return x - Math.floor(x);
  }

  function drawBackground(ctx, w, h) {
    const g = ctx.createRadialGradient(w * 0.35, h * 0.4, 20, w * 0.5, h * 0.5, w * 0.75);
    g.addColorStop(0, "#4a2a6e");
    g.addColorStop(0.35, "#1e1840");
    g.addColorStop(0.7, "#0c1028");
    g.addColorStop(1, "#05060f");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);

    for (let i = 0; i < 5; i++) {
      const cx = (rand(i + 1) * w) | 0;
      const cy = (rand(i + 7) * h) | 0;
      const rg = ctx.createRadialGradient(cx, cy, 0, cx, cy, 80 + i * 20);
      rg.addColorStop(0, i % 2 ? "rgba(90,40,140,0.35)" : "rgba(40,80,160,0.25)");
      rg.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = rg;
      ctx.fillRect(0, 0, w, h);
    }

    for (let i = 0; i < 140; i++) {
      const x = (rand(i + 20) * w) | 0;
      const y = (rand(i + 40) * h) | 0;
      const s = i % 9 === 0 ? 3 : 1;
      ctx.fillStyle = i % 6 === 0 ? "#c8e0ff" : "#7a88aa";
      ctx.fillRect(x, y, s, s);
    }
  }

  function drawPlanet(ctx, p) {
    const g = ctx.createRadialGradient(p.x - p.r * 0.3, p.y - p.r * 0.3, p.r * 0.1, p.x, p.y, p.r);
    g.addColorStop(0, "#8eb4e8");
    g.addColorStop(0.45, p.color);
    g.addColorStop(1, "#0a1020");
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
    ctx.fillStyle = g;
    ctx.fill();
    ctx.strokeStyle = "rgba(0,0,0,0.5)";
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  function drawRock(ctx, rock) {
    ctx.save();
    if (rock.cracked) {
      const glow = ctx.createRadialGradient(rock.x, rock.y, rock.r * 0.2, rock.x, rock.y, rock.r * 1.4);
      glow.addColorStop(0, "rgba(255,120,40,0.35)");
      glow.addColorStop(1, "rgba(255,80,0,0)");
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(rock.x, rock.y, rock.r * 1.4, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.beginPath();
    const n = 10;
    for (let i = 0; i < n; i++) {
      const ang = (i / n) * Math.PI * 2;
      const jitter = 0.75 + rand(rock.seed * 10 + i) * 0.35;
      const rr = rock.r * jitter;
      const x = rock.x + Math.cos(ang) * rr;
      const y = rock.y + Math.sin(ang) * rr;
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.closePath();
    const g = ctx.createRadialGradient(rock.x - 8, rock.y - 8, 4, rock.x, rock.y, rock.r);
    g.addColorStop(0, "#8a8a90");
    g.addColorStop(0.5, "#4a4a52");
    g.addColorStop(1, "#1a1a22");
    ctx.fillStyle = g;
    ctx.fill();
    ctx.strokeStyle = "#0a0a0c";
    ctx.lineWidth = 3;
    ctx.stroke();

    if (rock.cracked) {
      ctx.strokeStyle = "#ff7a28";
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(rock.x - rock.r * 0.4, rock.y - rock.r * 0.2);
      ctx.lineTo(rock.x, rock.y + rock.r * 0.1);
      ctx.lineTo(rock.x + rock.r * 0.35, rock.y - rock.r * 0.15);
      ctx.stroke();
    }
    ctx.restore();
  }

  function drawShot(ctx, shot) {
    ctx.save();
    ctx.translate(shot.x, shot.y);
    ctx.rotate(shot.a);
    const g = ctx.createLinearGradient(-6, 0, 40, 0);
    g.addColorStop(0, "rgba(255,220,80,0)");
    g.addColorStop(0.3, "rgba(255,200,60,0.9)");
    g.addColorStop(1, "rgba(255,255,200,1)");
    ctx.fillStyle = g;
    ctx.fillRect(0, -4, 40, 8);
    ctx.fillStyle = "#fff6c8";
    ctx.fillRect(26, -2, 14, 4);
    ctx.restore();
  }

  function drawExplosion(ctx, x, y) {
    const colors = ["#ffee88", "#ff9a2a", "#ff4a1a", "#fff"];
    for (let i = 0; i < 20; i++) {
      const ang = (i / 20) * Math.PI * 2;
      const dist = 16 + (i % 4) * 12;
      ctx.fillStyle = colors[i % colors.length];
      ctx.fillRect(x + Math.cos(ang) * dist - 3, y + Math.sin(ang) * dist - 3, 8, 8);
    }
    ctx.fillStyle = "#fff2a8";
    ctx.beginPath();
    ctx.arc(x, y, 16, 0, Math.PI * 2);
    ctx.fill();
  }

  function drawShipSprite(ctx, ship) {
    const img = assets[ship.sprite] || assets.player;
    if (!img.naturalWidth) return;
    const w = img.naturalWidth * ship.scale;
    const h = img.naturalHeight * ship.scale;
    ctx.save();
    ctx.translate(ship.x, ship.y);
    ctx.rotate(ship.a);
    const eg = ctx.createRadialGradient(-w * 0.45, 0, 2, -w * 0.55, 0, w * 0.35);
    eg.addColorStop(0, "rgba(120,220,255,0.7)");
    eg.addColorStop(0.4, "rgba(255,140,40,0.35)");
    eg.addColorStop(1, "rgba(255,80,0,0)");
    ctx.fillStyle = eg;
    ctx.beginPath();
    ctx.arc(-w * 0.5, 0, w * 0.35, 0, Math.PI * 2);
    ctx.fill();
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(img, -w / 2, -h / 2, w, h);
    ctx.restore();
    if (ship.exploding) drawExplosion(ctx, ship.x + 20, ship.y - 10);
  }

  function drawArena(canvas, world, cssW, cssH) {
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const w = cssW || canvas.width;
    const h = cssH || canvas.height;

    ctx.imageSmoothingEnabled = false;
    drawBackground(ctx, w, h);
    (world.planets || []).forEach((p) => drawPlanet(ctx, p));
    world.rocks.forEach((r) => drawRock(ctx, r));
    (world.shots || []).forEach((s) => drawShot(ctx, s));
    world.enemies.forEach((e) => drawShipSprite(ctx, e));
    drawShipSprite(ctx, world.you);

    const v = ctx.createRadialGradient(w / 2, h / 2, h * 0.35, w / 2, h / 2, h * 0.75);
    v.addColorStop(0, "rgba(0,0,0,0)");
    v.addColorStop(1, "rgba(0,0,0,0.4)");
    ctx.fillStyle = v;
    ctx.fillRect(0, 0, w, h);
  }

  function syncBars() {
    const hp = document.getElementById("bar-hp");
    const fuel = document.getElementById("bar-fuel");
    const ammo = document.getElementById("bar-ammo");
    if (hp) hp.style.width = state.hp + "%";
    if (fuel) fuel.style.width = state.fuel + "%";
    if (ammo) ammo.style.width = state.ammo + "%";
  }

  const logEl = document.getElementById("game-log");
  function log(msg) {
    if (logEl) logEl.textContent = msg;
  }

  function arenaSize() {
    return {
      w: window.innerWidth,
      h: window.innerHeight,
    };
  }

  function tick() {
    if (!playing) return;
    const { w, h } = arenaSize();
    const speed = 5.5;
    const turn = 0.05;

    if (keys.left) state.you.a -= turn;
    if (keys.right) state.you.a += turn;
    if (keys.up) {
      state.you.x += Math.cos(state.you.a) * speed;
      state.you.y += Math.sin(state.you.a) * speed;
      state.fuel = Math.max(0, state.fuel - 0.04);
    }
    if (keys.down) {
      state.you.x -= Math.cos(state.you.a) * speed * 0.55;
      state.you.y -= Math.sin(state.you.a) * speed * 0.55;
      state.fuel = Math.max(0, state.fuel - 0.02);
    }

    state.you.x = Math.max(40, Math.min(w - 40, state.you.x));
    state.you.y = Math.max(40, Math.min(h - 40, state.you.y));

    if (shootCooldown > 0) shootCooldown -= 1;
    if (keys.shoot && shootCooldown <= 0 && state.ammo > 0) {
      state.shots.push({
        x: state.you.x + Math.cos(state.you.a) * 90,
        y: state.you.y + Math.sin(state.you.a) * 90,
        a: state.you.a,
        life: 55,
      });
      state.ammo = Math.max(0, state.ammo - 2);
      shootCooldown = 12;
      log("Выстрел → боеприпасы");
    }

    state.shots = state.shots
      .map((s) => ({
        ...s,
        x: s.x + Math.cos(s.a) * 9,
        y: s.y + Math.sin(s.a) * 9,
        life: (s.life ?? 40) - 1,
      }))
      .filter((s) => s.life > 0 && s.x > -20 && s.y > -20 && s.x < w + 20 && s.y < h + 20);

    syncBars();
    drawArena(document.getElementById("arena"), state, w, h);
    gameLoopId = requestAnimationFrame(tick);
  }

  function startLoop() {
    stopLoop();
    gameLoopId = requestAnimationFrame(tick);
  }

  function stopLoop() {
    if (gameLoopId) cancelAnimationFrame(gameLoopId);
    gameLoopId = 0;
  }

  function mapKey(code, down) {
    switch (code) {
      case "KeyW":
      case "ArrowUp":
        keys.up = down;
        return true;
      case "KeyS":
      case "ArrowDown":
        keys.down = down;
        return true;
      case "KeyA":
      case "ArrowLeft":
        keys.left = down;
        return true;
      case "KeyD":
      case "ArrowRight":
        keys.right = down;
        return true;
      case "Space":
        keys.shoot = down;
        return true;
      default:
        return false;
    }
  }

  window.addEventListener("keydown", (e) => {
    if (!playing) return;

    if (e.code === "Escape") {
      e.preventDefault();
      show("result");
      return;
    }
    if (e.code === "KeyH" && !e.repeat) {
      keysHelp?.classList.toggle("hidden");
      return;
    }
    if (e.code === "KeyR" && !e.repeat) {
      state.fuel = Math.min(100, state.fuel + 25);
      syncBars();
      log("Заправка → топливо +");
      return;
    }
    if (mapKey(e.code, true)) e.preventDefault();
  });

  window.addEventListener("keyup", (e) => {
    if (!playing) return;
    if (mapKey(e.code, false)) e.preventDefault();
  });

  window.addEventListener("resize", () => {
    if (!playing) return;
    resizeArena();
  });

  window.addEventListener("blur", () => {
    keys.up = keys.down = keys.left = keys.right = keys.shoot = false;
  });

  whenReady(() => {
    show("game");
  });
})();
