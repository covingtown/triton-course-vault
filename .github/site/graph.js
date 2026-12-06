// Home page background: the vault as a slowly turning 3D network (school, departments,
// courses, lectures). Data comes from graph.json, written by build.py. No libraries.
(function () {
  var canvas = document.getElementById("graph");
  if (!canvas) return;
  var tip = document.getElementById("graph-tip");
  var ctx = canvas.getContext("2d");
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var still = calm || matchMedia("(max-width: 700px), (pointer: coarse)").matches;
  var RADIUS = [9, 7, 5, 2.6], REST = [0, 120, 110, 75];  // by kind: school, department, course, lecture
  var nodes, edges, W = 0, H = 0, raf = 0, last = 0, hover = null;
  var angle = .6, born = 0, rxz = 1, ex = 1, ey = 1, grown = still;

  fetch(canvas.dataset.src).then(function (r) { return r.json(); }).then(function (g) {
    nodes = g.nodes;
    edges = g.edges.map(function (e) { return [nodes[e[0]], nodes[e[1]]]; });
    layout3d();
    size();
    draw(0);
    start();
  }).catch(function () {});

  function size() {
    var d = Math.min(window.devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * d; canvas.height = H * d;
    ctx.setTransform(d, 0, 0, d, 0, 0);
  }

  // Settle the network once, then only turn it: no jitter. The start positions are fixed
  // (a spiral on a sphere), so the shape is the same on every visit.
  function layout3d() {
    var N = nodes.length;
    nodes.forEach(function (n, i) {
      var y = 1 - 2 * (i + .5) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996;
      n.x = 250 * r * Math.cos(a); n.y = 250 * y; n.z = 250 * r * Math.sin(a);
      n.at = n.kind * 500 + (i % 37) * 14;  // when it appears as the network builds, in ms
    });
    for (var k = 0; k < 300; k++) {
      var cool = 1 - k / 320;
      nodes.forEach(function (n) { n.dx = -n.x * .004; n.dy = -n.y * .017; n.dz = -n.z * .004; });
      for (var i = 0; i < N; i++) {
        var a = nodes[i];
        for (var j = i + 1; j < N; j++) {
          var b = nodes[j], x = a.x - b.x, y = a.y - b.y, z = a.z - b.z;
          var f = (a.kind < 3 && b.kind < 3 ? 900 : 420) / (x * x + y * y + z * z + 1);
          a.dx += x * f; a.dy += y * f; a.dz += z * f; b.dx -= x * f; b.dy -= y * f; b.dz -= z * f;
        }
      }
      edges.forEach(function (e) {
        var p = e[0], q = e[1], x = q.x - p.x, y = q.y - p.y, z = q.z - p.z;
        var d = Math.sqrt(x * x + y * y + z * z) || 1, s = .04 * (d - REST[q.kind]) / d;
        p.dx += x * s; p.dy += y * s; p.dz += z * s; q.dx -= x * s; q.dy -= y * s; q.dz -= z * s;
      });
      nodes.forEach(function (n) {
        var d = Math.sqrt(n.dx * n.dx + n.dy * n.dy + n.dz * n.dz) || 1, s = Math.min(d, 20 * cool) / d;
        n.x += n.dx * s; n.y += n.dy * s; n.z += n.dz * s;
      });
    }
    var mid = [0, 0, 0];
    nodes.forEach(function (n) { mid[0] += n.x / N; mid[1] += n.y / N; mid[2] += n.z / N; });
    nodes.forEach(function (n) {
      n.x -= mid[0]; n.y -= mid[1]; n.z -= mid[2];
      rxz = Math.max(rxz, Math.sqrt(n.x * n.x + n.z * n.z));
    });
    // The furthest each node reaches on screen over a whole turn, so none ever leaves the frame.
    var far = rxz * 4;
    nodes.forEach(function (n) {
      var r = Math.sqrt(n.x * n.x + n.z * n.z);
      ex = Math.max(ex, r * far / Math.sqrt(far * far - r * r));
      ey = Math.max(ey, Math.abs(n.y) * far / (far - r));
    });
  }

  // Turn around the vertical axis and project with a little perspective.
  function project(t) {
    var c = Math.cos(angle), s = Math.sin(angle);
    var k = Math.min((W / 2 - 14) / ex, (H / 2 - 14) / ey), far = rxz * 4;
    nodes.forEach(function (n) {
      var x = n.x * c - n.z * s, z = n.x * s + n.z * c, p = far / (far + z);
      n.sx = W / 2 + x * k * p; n.sy = H / 2 + n.y * k * p; n.p = p;
      n.near = Math.max(0, Math.min(1, .5 - z / (2 * rxz)));  // 0 at the back, 1 at the front
      n.show = grown ? 1 : Math.max(0, Math.min(1, (t - born - n.at) / 600));
    });
  }

  function draw(t) {
    var color = getComputedStyle(document.documentElement).getPropertyValue("--accent").trim();
    project(t);
    ctx.clearRect(0, 0, W, H);
    ctx.strokeStyle = ctx.fillStyle = color;
    ctx.lineWidth = 1;
    edges.forEach(function (e) {
      var a = e[0], b = e[1], g = b.show;  // a link reaches out from its parent as the child appears
      if (!g) return;
      ctx.globalAlpha = hover === a || hover === b ? .8 : .08 + .22 * (a.near + b.near) / 2;
      ctx.beginPath(); ctx.moveTo(a.sx, a.sy);
      ctx.lineTo(a.sx + (b.sx - a.sx) * g, a.sy + (b.sy - a.sy) * g); ctx.stroke();
    });
    nodes.forEach(function (n) {
      ctx.globalAlpha = (n === hover ? 1 : .18 + .55 * n.near) * n.show;
      ctx.beginPath(); ctx.arc(n.sx, n.sy, RADIUS[n.kind] * n.p + (n === hover ? 2 : 0), 0, 6.283); ctx.fill();
    });
    ctx.globalAlpha = 1;
  }

  function frame(t) {
    raf = requestAnimationFrame(frame);
    if (!born) born = t;
    if (t - last < 33) return;  // about 30 frames a second
    if (!hover) angle += Math.min(t - last, 100) * .00004;  // a full turn in about 2.5 minutes
    last = t;
    if (t - born > 3000) grown = true;
    draw(t);
  }
  function start() { if (!still && !raf && !document.hidden) raf = requestAnimationFrame(frame); }
  function stop() { cancelAnimationFrame(raf); raf = 0; }
  document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });

  var timer;
  addEventListener("resize", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      if (nodes) { size(); draw(last); }
    }, 200);
  });
  new MutationObserver(function () { if (nodes) draw(last); })
    .observe(document.documentElement, { attributes: true });

  // The canvas sits behind the page, so pointer events are read from the document and
  // ignored over anything in front of it.
  var FRONT = "a, button, input, summary, nav, header, footer, h1, h2, p, li, .stats span";
  function nodeAt(e) {
    if (!nodes || e.target.closest(FRONT)) return null;
    var r = canvas.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    var best = null, bd = e.pointerType === "touch" ? 324 : 100;
    nodes.forEach(function (n) {
      if (!n.show) return;
      var d = (n.sx - x) * (n.sx - x) + (n.sy - y) * (n.sy - y);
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
      tip.style.left = Math.max(8, Math.min(n.sx + canvas.getBoundingClientRect().left + 12, W - tip.offsetWidth - 8)) + "px";
      tip.style.top = (n.sy + canvas.getBoundingClientRect().top - 12) + "px";
    }
    if (still && nodes) draw(last);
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
