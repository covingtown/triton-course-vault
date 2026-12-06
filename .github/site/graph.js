// Home page background: the vault as a slowly drifting graph (courses and their lectures).
// Data comes from graph.json, written by build.py. No libraries.
(function () {
  var canvas = document.getElementById("graph");
  if (!canvas) return;
  var tip = document.getElementById("graph-tip");
  var ctx = canvas.getContext("2d");
  var still = matchMedia("(prefers-reduced-motion: reduce)").matches ||
              matchMedia("(max-width: 700px), (pointer: coarse)").matches;
  var nodes, edges, W = 0, H = 0, raf = 0, last = 0, hover = null;

  fetch(canvas.dataset.src).then(function (r) { return r.json(); }).then(function (g) {
    nodes = g.nodes;
    edges = g.edges.map(function (e) { return [nodes[e[0]], nodes[e[1]]]; });
    layout();
    start();
  }).catch(function () {});

  function size() {
    var d = Math.min(window.devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * d; canvas.height = H * d;
    ctx.setTransform(d, 0, 0, d, 0, 0);
  }

  // Course hubs sit on a jittered grid over the whole window; lectures start around their hub.
  function layout() {
    size();
    var hubs = nodes.filter(function (n) { return n.hub; });
    var cols = Math.max(2, Math.round(Math.sqrt(hubs.length * W / H)));
    var rows = Math.ceil(hubs.length / cols), byGroup = {};
    hubs.forEach(function (h, i) {
      var inRow = Math.min(cols, hubs.length - Math.floor(i / cols) * cols);
      h.ax = W * ((i % cols) + .5 + (i * 7 % 5 - 2) * .06) / inRow;
      h.ay = H * (Math.floor(i / cols) + .5 + (i * 3 % 5 - 2) * .07) / rows;
      h.x = h.ax; h.y = h.ay; h.hue = Math.round(i * 137.5) % 360;
      byGroup[h.group] = h; h.count = 0;
    });
    nodes.forEach(function (n, i) {
      var h = byGroup[n.group];
      n.vx = n.vy = 0; n.phase = i * 2.4; n.hue = h.hue;
      if (n.hub) return;
      var a = h.count * 2.4, r = 16 + 8 * Math.sqrt(h.count++);
      n.x = h.x + r * Math.cos(a); n.y = h.y + r * Math.sin(a);
    });
    for (var k = 0; k < 150; k++) step(0);
    draw();
  }

  function step(t) {
    var i, j, a, b, dx, dy, d2, f;
    for (i = 0; i < nodes.length; i++) {
      a = nodes[i];
      for (j = i + 1; j < nodes.length; j++) {
        b = nodes[j]; dx = a.x - b.x; dy = a.y - b.y; d2 = dx * dx + dy * dy + .1;
        if (d2 > 6400) continue;
        f = 22 / d2;
        a.vx += dx * f; a.vy += dy * f; b.vx -= dx * f; b.vy -= dy * f;
      }
    }
    edges.forEach(function (e) {
      var p = e[0], q = e[1], x = q.x - p.x, y = q.y - p.y, d = Math.sqrt(x * x + y * y) || 1;
      var k = p.group === q.group ? .006 * (d - 48) / d : .0002;
      p.vx += x * k; p.vy += y * k; q.vx -= x * k; q.vy -= y * k;
    });
    nodes.forEach(function (n) {
      if (n.hub) { n.vx += (n.ax - n.x) * .02; n.vy += (n.ay - n.y) * .02; }
      if (t) { n.vx += Math.cos(t / 4000 + n.phase) * .012; n.vy += Math.sin(t / 5000 + n.phase) * .012; }
      n.vx *= .85; n.vy *= .85;
      if (n !== hover) { n.x += n.vx; n.y += n.vy; }
    });
  }

  function draw() {
    var dark = getComputedStyle(document.documentElement).colorScheme === "dark";
    var light = dark ? "68%" : "46%";
    ctx.clearRect(0, 0, W, H);
    ctx.lineWidth = 1;
    edges.forEach(function (e) {
      var on = hover && (e[0].group === hover.group);
      ctx.strokeStyle = "hsla(" + e[1].hue + ",60%," + light + "," + (on ? .7 : .22) + ")";
      ctx.beginPath(); ctx.moveTo(e[0].x, e[0].y); ctx.lineTo(e[1].x, e[1].y); ctx.stroke();
    });
    nodes.forEach(function (n) {
      var on = hover && n.group === hover.group;
      ctx.fillStyle = "hsla(" + n.hue + ",65%," + light + "," + (on ? .95 : .45) + ")";
      ctx.beginPath(); ctx.arc(n.x, n.y, (n.hub ? 7 : 3.2) + (n === hover ? 2 : 0), 0, 6.283); ctx.fill();
    });
  }

  function frame(t) {
    raf = requestAnimationFrame(frame);
    if (t - last < 33) return;  // about 30 frames a second is plenty for a slow drift
    last = t; step(t); draw();
  }
  function start() { if (!still && !raf && !document.hidden) raf = requestAnimationFrame(frame); }
  function stop() { cancelAnimationFrame(raf); raf = 0; }
  document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });

  var timer;
  addEventListener("resize", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      if (nodes && (canvas.clientWidth !== W || canvas.clientHeight !== H)) layout();
    }, 200);
  });
  new MutationObserver(function () { if (nodes) draw(); })
    .observe(document.documentElement, { attributes: true });

  // The canvas sits behind the page, so pointer events are read from the document and
  // ignored over anything in front of it.
  var FRONT = "a, button, input, summary, nav, header, footer, h1, h2, p, li, .stats span";
  function nodeAt(e) {
    if (!nodes || e.target.closest(FRONT)) return null;
    var r = canvas.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    var best = null, bd = e.pointerType === "touch" ? 324 : 100;
    nodes.forEach(function (n) {
      var d = (n.x - x) * (n.x - x) + (n.y - y) * (n.y - y);
      if (d < bd) { bd = d; best = n; }
    });
    return best;
  }
  function setHover(n) {
    hover = n;
    document.body.style.cursor = n ? "pointer" : "";
    tip.hidden = !n;
    if (n) {
      tip.textContent = n.label;
      tip.style.left = Math.max(8, Math.min(n.x + 12, W - tip.offsetWidth - 8)) + "px";
      tip.style.top = (n.y + canvas.getBoundingClientRect().top - 12) + "px";
    }
    if (still && nodes) draw();
  }
  document.addEventListener("pointermove", function (e) {
    var n = nodeAt(e);
    if (n !== hover) setHover(n);
  });
  document.addEventListener("click", function (e) {
    var n = nodeAt(e);
    if (!n) return;
    if (e.metaKey || e.ctrlKey) window.open(n.url); else location.href = n.url;
  });
})();
