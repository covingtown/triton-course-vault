// Home page background: the vault as a slowly turning 3D network (school, departments,
// courses, lectures). Signals travel up it and burst out from a node you touch; it can be
// dragged and zoomed, and a click flies to a node and offers its page.
// Data comes from graph.json, written by build.py. No libraries.
(function () {
  var canvas = document.getElementById("graph");
  if (!canvas) return;
  var tip = document.getElementById("graph-tip");
  var ctx = canvas.getContext("2d");
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var still = calm;  // only reduced motion holds it still; phones turn like desktops
  var RADIUS = [9, 7, 5, 2.6], REST = [0, 120, 110, 75];  // by kind: school, department, course, lecture
  var nodes, edges, W = 0, H = 0, raf = 0, last = 0, hover = null;
  var HOME = { angle: .6, tilt: 0, zoom: 1, panX: 0, panY: 0 };
  var tilt = 0, zoom = 1, panX = 0, panY = 0, pulses = [], fired = 0, glow = null, glowColor = "";
  var focus = null, bursts = [], burstFrom = null, burstAt = 0;
  var card = document.getElementById("graph-card");
  var drag = null, held = null, touches = {}, moved = false, reset = document.getElementById("graph-reset");
  var angle = HOME.angle, born = 0, rxz = 1, ex = 1, ey = 1, grown = still;

  fetch(canvas.dataset.src).then(function (r) { return r.json(); }).then(function (g) {
    nodes = g.nodes;
    edges = g.edges.map(function (e) { return [nodes[e[0]], nodes[e[1]]]; });
    edges.forEach(function (e, i) {
      if (e[0].kind < e[1].kind) { e[1].up = e[0]; e[1].link = e; }  // the parent: school, department or course
      e.bend = (i % 2 ? 1 : -1) * (.08 + (i % 5) * .02);
    });
    nodes.forEach(function (n) { n.adj = []; });
    edges.forEach(function (e) { e[0].adj.push(e); e[1].adj.push(e); });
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

  // Forces, as in Obsidian's graph view: each is a multiple of the starting value, set from
  // the cog menu and kept in this browser.
  var F = { center: 1, link: 1, repel: 1, distance: 1 }, live = false, homing = false, steps = 0;
  try {
    var saved = JSON.parse(localStorage.getItem("tcv-graph") || "{}");
    for (var key in F) if (saved[key] >= .2 && saved[key] <= 3) F[key] = saved[key];
  } catch (e) {}

  // One step of the simulation. No node moves further than cap; a dragged node stays put.
  function tick(cap, damped) {
    var N = nodes.length;
    // Longer links loosen the pull to the center too, or it would cancel most of the change.
    var g = F.center / (F.distance * F.distance);
    nodes.forEach(function (n) { n.dx = -n.x * .007 * g; n.dy = -n.y * .007 * g; n.dz = -n.z * .007 * g; });  // equal on every axis
    for (var i = 0; i < N; i++) {
      var a = nodes[i];
      for (var j = i + 1; j < N; j++) {
        var b = nodes[j], x = a.x - b.x, y = a.y - b.y, z = a.z - b.z;
        var f = F.repel * (a.kind < 3 && b.kind < 3 ? 900 : 420) / (x * x + y * y + z * z + 1);
        a.dx += x * f; a.dy += y * f; a.dz += z * f; b.dx -= x * f; b.dy -= y * f; b.dz -= z * f;
      }
    }
    edges.forEach(function (e) {
      var p = e[0], q = e[1], x = q.x - p.x, y = q.y - p.y, z = q.z - p.z;
      var d = Math.sqrt(x * x + y * y + z * z) || 1, s = .04 * F.link * (d - REST[q.kind] * F.distance) / d;
      p.dx += x * s; p.dy += y * s; p.dz += z * s; q.dx -= x * s; q.dy -= y * s; q.dz -= z * s;
    });
    var most = 0;  // the furthest any node moved this step
    nodes.forEach(function (n) {
      if (n === held) return;
      // Nodes with many links are damped while live, so stiff settings don't make them shake.
      var soft = damped ? Math.min(1, .8 / (.04 * F.link * n.links + .05 * F.center + .05)) : 1;
      var d = Math.sqrt(n.dx * n.dx + n.dy * n.dy + n.dz * n.dz) || 1, s = Math.min(d * soft, cap) / d;
      n.x += n.dx * s; n.y += n.dy * s; n.z += n.dz * s;
      most = Math.max(most, d * s);
    });
    return most;
  }

  // One frame of movement. Three cases: a node is being dragged (the forces pull the others
  // after it), a slider moved (the forces find a new resting shape), or something was let go
  // (every node eases back to its resting place, however far away it was left).
  var changing = false;
  function settle() {
    if (homing) {
      var far = 0;
      nodes.forEach(function (n) {
        var x = n.rest[0] - n.x, y = n.rest[1] - n.y, z = n.rest[2] - n.z;
        far = Math.max(far, Math.abs(x), Math.abs(y), Math.abs(z));
        n.x += x * .12; n.y += y * .12; n.z += z * .12;
      });
      if (far < rxz * .001) {
        nodes.forEach(function (n) { n.x = n.rest[0]; n.y = n.rest[1]; n.z = n.rest[2]; });
        homing = live = false;
      }
      return;
    }
    // The step limit follows the size of the graph, and shrinks after a while so a stiff
    // setting can't keep it trembling.
    var moved = tick(rxz * .012 * Math.pow(.99, Math.max(0, steps++ - 200)), true);
    if (changing) nodes.forEach(function (n) { n.rest = [n.x, n.y, n.z]; });
    if (moved < rxz * .0002 && !held) live = changing = false;
  }

  // The i-th of n points spread evenly over a sphere of radius r around a center.
  function onSphere(i, n, r, at) {
    var y = 1 - 2 * (i + .5) / n, q = Math.sqrt(1 - y * y), a = i * 2.39996;
    return [at[0] + r * q * Math.cos(a), at[1] + r * y, at[2] + r * q * Math.sin(a)];
  }
  function place(n, p) { n.x = p[0]; n.y = p[1]; n.z = p[2]; }

  // Settle the network once. Courses start spread evenly in every direction, with their
  // lectures around them and each department between its courses, so the shape is round.
  // The start is fixed, so it's the same on every visit; after that it only moves when
  // someone moves it.
  function layout3d() {
    var N = nodes.length;
    var courses = nodes.filter(function (n) { return n.kind === 2; });
    nodes.forEach(function (n, i) {
      place(n, onSphere(i, N, 40, [0, 0, 0]));
      n.at = n.kind * 500 + (i % 37) * 14;  // when it appears as the network builds, in ms
      n.links = 0; n.kids = [];
    });
    edges.forEach(function (e) { if (e[1].up === e[0]) e[0].kids.push(e[1]); });
    courses.forEach(function (c, i) {
      place(c, onSphere(i, courses.length, 200, [0, 0, 0]));
      c.kids.forEach(function (l, j) { place(l, onSphere(j, c.kids.length, 70, [c.x, c.y, c.z])); });
    });
    nodes.forEach(function (d) {
      if (d.kind !== 1 || !d.kids.length) return;
      var m = [0, 0, 0];
      d.kids.forEach(function (c) { m[0] += c.x / d.kids.length; m[1] += c.y / d.kids.length; m[2] += c.z / d.kids.length; });
      place(d, [m[0] * .5, m[1] * .5, m[2] * .5]);
    });
    edges.forEach(function (e) { e[0].links++; e[1].links++; });
    var mine = {};
    for (var key in F) { mine[key] = F[key]; F[key] = 1; }
    for (var k = 0; k < 300; k++) tick(20 * (1 - k / 320));
    var mid = [0, 0, 0];
    nodes.forEach(function (n) { mid[0] += n.x / N; mid[1] += n.y / N; mid[2] += n.z / N; });
    nodes.forEach(function (n) { n.x -= mid[0]; n.y -= mid[1]; n.z -= mid[2]; n.home = [n.x, n.y, n.z]; });
    var own = false;
    for (var f in F) { F[f] = mine[f]; own = own || mine[f] !== 1; }
    fit();
    for (var j = 0; own && j < 300; j++) tick(rxz * .012, true);
    nodes.forEach(function (n) { n.rest = [n.x, n.y, n.z]; });
    fit();
  }

  // The furthest each node reaches on screen over a whole turn, so the view frames them all.
  function fit() {
    rxz = ex = ey = 1;
    nodes.forEach(function (n) { rxz = Math.max(rxz, Math.sqrt(n.x * n.x + n.z * n.z)); });
    var far = rxz * 4;
    nodes.forEach(function (n) {
      var r = Math.sqrt(n.x * n.x + n.z * n.z);
      ex = Math.max(ex, r * far / Math.sqrt(far * far - r * r));
      ey = Math.max(ey, Math.abs(n.y) * far / (far - r));
    });
  }

  // Start moving: "drag" while a node is held, "forces" after a slider change, "back" after
  // letting go, and "defaults" to return to the starting shape.
  function wake(why) {
    live = true; steps = 0;
    homing = why === "back" || why === "defaults";
    if (why === "forces") changing = true;
    if (why === "defaults") {
      changing = false;
      nodes.forEach(function (n) { n.rest = n.home.slice(); });
    }
    if (calm && !held) {  // reduced motion: jump to the result
      for (var i = 0; live && i < 600; i++) settle();
      redraw();
    } else if (calm) { settle(); redraw(); }
    else start();
  }

  // Turn around the vertical axis and project with a little perspective.
  function project(t) {
    var c = Math.cos(angle), s = Math.sin(angle), ct = Math.cos(tilt), st = Math.sin(tilt);
    var k = Math.min((W / 2 - 14) / ex, (H / 2 - 14) / ey), far = rxz * 4;
    nodes.forEach(function (n) {
      var x = n.x * c - n.z * s, z0 = n.x * s + n.z * c;
      var y = n.y * ct - z0 * st, z = n.y * st + z0 * ct, p = far / Math.max(far + z, far * .3);
      n.cz = z; n.k = k * zoom * p;
      n.sx = W / 2 + panX + x * k * zoom * p; n.sy = H / 2 + panY + y * k * zoom * p; n.p = p;
      n.near = Math.max(0, Math.min(1, .5 - z / (2 * rxz)));  // 0 at the back, 1 at the front
      n.show = grown ? 1 : Math.max(0, Math.min(1, (t - born - n.at) / 600));
    });
  }

  // A link is a gentle curve; this is its control point.
  function bend(e) {
    var a = e[0], b = e[1];
    return [(a.sx + b.sx) / 2 - (b.sy - a.sy) * e.bend, (a.sy + b.sy) / 2 + (b.sx - a.sx) * e.bend];
  }
  function along(a, m, b, u) {
    var v = 1 - u;
    return [v * v * a.sx + 2 * v * u * m[0] + u * u * b.sx, v * v * a.sy + 2 * v * u * m[1] + u * u * b.sy];
  }

  // A soft halo, drawn once per color and stamped behind nodes and signals.
  function halo(color) {
    if (color === glowColor) return;
    glowColor = color;
    glow = document.createElement("canvas");
    glow.width = glow.height = 64;
    var g = glow.getContext("2d");
    g.fillStyle = color; g.fillRect(0, 0, 64, 64);
    var fade = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    fade.addColorStop(0, "rgba(0,0,0,.3)"); fade.addColorStop(1, "rgba(0,0,0,0)");
    g.globalCompositeOperation = "destination-in"; g.fillStyle = fade; g.fillRect(0, 0, 64, 64);
  }
  function stamp(x, y, r, alpha) {
    r /= 2;  // halo radius, halved at Eric's request
    ctx.globalAlpha = alpha; ctx.drawImage(glow, x - r, y - r, 2 * r, 2 * r);
  }

  // The route from a node up to its school.
  function route(n) {
    var r = [];
    for (; n; n = n.up) r.push(n);
    return r;
  }

  function draw(t) {
    var style = getComputedStyle(document.documentElement);
    var color = style.getPropertyValue("--accent").trim();
    var path = route(hover || focus);  // the node in focus stays lit
    halo(color);
    project(t);
    follow();
    // While the view follows a node, others move under a resting pointer: keep the label with
    // its node, and drop it once the node has moved away.
    if (focus && hover && pointer) {
      var box = canvas.getBoundingClientRect();
      if (Math.hypot(hover.sx + box.left - pointer.x, hover.sy + box.top - pointer.y) > 18) setHover(null, true);
      else placeTip();
    }
    ctx.clearRect(0, 0, W, H);
    ctx.strokeStyle = ctx.fillStyle = color;
    edges.forEach(function (e) {
      var a = e[0], b = e[1], g = b.show;  // a link reaches out from its parent as the child appears
      if (!g) return;
      var lit = path.indexOf(b) >= 0 && b.up === a;
      ctx.lineWidth = lit ? 2.2 : 1;
      ctx.globalAlpha = lit ? 1 : hover === a || hover === b ? .6 : .08 + .22 * (a.near + b.near) / 2;
      var m = bend(e);
      ctx.beginPath(); ctx.moveTo(a.sx, a.sy);
      // The first g of the curve.
      var end = along(a, m, b, g);
      ctx.quadraticCurveTo(a.sx + (m[0] - a.sx) * g, a.sy + (m[1] - a.sy) * g, end[0], end[1]);
      ctx.stroke();
    });
    nodes.forEach(function (n) {
      if (!n.show) return;
      var lit = path.indexOf(n) >= 0;
      var r = RADIUS[n.kind] * n.p * Math.sqrt(zoom);
      var flash = n.flash ? Math.max(0, 1 - (t - n.flash) / 500) : 0;  // a signal just arrived
      stamp(n.sx, n.sy, r * (3 + 2 * flash), (lit ? .9 : .15 + .35 * n.near + .5 * flash) * n.show);
      ctx.globalAlpha = (lit ? 1 : .18 + .55 * n.near) * n.show;
      ctx.beginPath(); ctx.arc(n.sx, n.sy, r + (lit ? 2 : 0), 0, 6.283); ctx.fill();
    });
    pulses.forEach(function (s) {
      var b = s.node, at = along(b.up, bend(b.link), b, 1 - s.u);
      stamp(at[0], at[1], 5.5, .9);
      ctx.globalAlpha = .95;
      ctx.beginPath(); ctx.arc(at[0], at[1], 1.1, 0, 6.283); ctx.fill();
    });
    bursts.forEach(function (s) {
      var e = s.edge, at = along(e[0], bend(e), e[1], s.from === e[0] ? s.u : 1 - s.u);
      var fade = 1 - .28 * (s.hop - 1);
      stamp(at[0], at[1], 8, .9 * fade);
      ctx.globalAlpha = fade;
      ctx.beginPath(); ctx.arc(at[0], at[1], 1.6, 0, 6.283); ctx.fill();
    });
    // Names along the lit route (the hovered node itself has the tooltip).
    ctx.font = "600 12px -apple-system, BlinkMacSystemFont, sans-serif";
    ctx.lineWidth = 3; ctx.lineJoin = "round";
    path.slice(1).filter(function (n) { return n !== focus; }).forEach(function (n) {
      var name = n.kind === 2 ? n.label.split(":")[0] : n.label, x = n.sx + 10, y = n.sy + 4;
      ctx.globalAlpha = 1;
      ctx.strokeStyle = style.getPropertyValue("--bg").trim(); ctx.strokeText(name, x, y);
      ctx.fillStyle = style.getPropertyValue("--fg").trim(); ctx.fillText(name, x, y);
    });
    ctx.globalAlpha = 1;
    placeCard();
  }

  // A burst runs outward from a node along its links, three links deep, fading as it goes.
  function burst(n, again) {
    var now = performance.now();
    if (still || !n || (n === burstFrom && now - burstAt < (again || 900))) return;
    burstFrom = n; burstAt = now;
    var seen = new Set([n]);
    n.flash = last;
    spreadFrom(n, 1, seen);
  }
  function spreadFrom(n, hop, seen) {
    n.adj.forEach(function (e) {
      var to = e[0] === n ? e[1] : e[0];
      if (seen.has(to)) return;
      seen.add(to);
      bursts.push({ edge: e, from: n, to: to, u: 0, hop: hop, seen: seen });
    });
  }
  function spreadBursts(t, dt) {
    var arrived = [];
    bursts = bursts.filter(function (s) {
      s.u += dt / 350;
      if (s.u < 1) return true;
      arrived.push(s);
      return false;
    });
    arrived.forEach(function (s) {
      s.to.flash = t;
      if (s.hop < 3) spreadFrom(s.to, s.hop + 1, s.seen);
    });
  }

  // The card beside the node in focus.
  function placeCard() {
    if (!focus) return;
    var r = canvas.getBoundingClientRect(), x = focus.sx + 18, y = focus.sy - 20;
    if (x + card.offsetWidth > W - 8) x = focus.sx - card.offsetWidth - 18;
    if (x < 8) {  // a narrow screen: under the node, not over it
      x = Math.max(8, Math.min(focus.sx - card.offsetWidth / 2, W - card.offsetWidth - 8));
      y = focus.sy + 22;
    }
    y = Math.max(8, Math.min(y, H - card.offsetHeight - 8));
    card.style.left = (r.left + x) + "px";
    card.style.top = (r.top + y) + "px";
  }

  // Fly to a node: bring it to the middle, closer, and show its card. The network keeps
  // turning and the camera follows, so the node and its card stay where they are.
  var gliding = 0, offX = 0, offY = 0;
  // The zoom at which every node linked to this one stays on screen through a whole turn,
  // with this one held in the middle.
  function around(n) {
    var was = [angle, zoom, panX, panY], wide = 1, tall = 1;
    zoom = 1; panX = panY = 0;
    var others = n.adj.map(function (e) { return e[0] === n ? e[1] : e[0]; });
    for (var i = 0; i < 36; i++) {
      angle = i * Math.PI / 18;
      project(last);
      others.forEach(function (m) {
        wide = Math.max(wide, Math.abs(m.sx - n.sx)); tall = Math.max(tall, Math.abs(m.sy - n.sy));
      });
    }
    angle = was[0]; zoom = was[1]; panX = was[2]; panY = was[3];
    project(last);
    // Room is left at the edges for the title and the corner boxes.
    var fits = Math.min((W / 2 - Math.min(50, W * .08)) / wide, (H / 2 - Math.min(90, H * .12)) / tall);
    return Math.max(.3, Math.min(n.kind === 3 ? 2.2 : 2.8, fits));
  }
  function open(n) {
    setHover(null);
    focus = n;
    card.querySelector("p").textContent = n.label;
    var about = card.querySelector(".about"), time = card.querySelector(".time");
    about.innerHTML = n.about || "";  // written and escaped by build.py
    about.hidden = !n.about;
    time.textContent = n.min ? n.min + " min read" : "";
    if (window.katex) about.querySelectorAll(".math").forEach(function (el) {
      katex.render(el.textContent, el, { throwOnError: false });
    });
    var link = card.querySelector("a");
    link.href = n.url;
    link.textContent = ["See courses", "See courses", "Open course", "Open guide"][n.kind];
    card.classList.toggle("wide", !!n.about);
    card.hidden = false;
    reset.disabled = false;
    offX = n.sx - W / 2; offY = n.sy - H / 2;
    gliding = around(n);
    bursts = []; burstFrom = null;
    if (calm) { zoom = gliding; gliding = offX = offY = 0; redraw(); }
    else { burst(n); start(); }
  }
  // Called once the nodes are projected: shift the view so the focused node sits at the
  // middle (or, while still flying there, a shrinking distance from it).
  function follow() {
    if (!focus || held === focus) return;
    var dx = W / 2 + offX - focus.sx, dy = H / 2 + offY - focus.sy;
    panX += dx; panY += dy;
    nodes.forEach(function (n) { n.sx += dx; n.sy += dy; });
  }
  function glide() {
    offX *= .85; offY *= .85;
    if (!gliding) return;
    zoom += (gliding - zoom) * .15;
    if (Math.abs(gliding - zoom) < .01) gliding = 0;
  }
  function close() {
    focus = null; gliding = 0; card.hidden = true;
    redraw();
  }

  // Signals: now and then one starts at a lecture and climbs to the school.
  function signals(t, dt) {
    var leaves = nodes.filter(function (n) { return n.kind === 3 && n.up; });
    // One every 1.2 s at 224 guides, growing with the square root of the guide count,
    // and never more often than every 0.5 s.
    var every = Math.max(500, 1200 * Math.sqrt(224 / (leaves.length || 1)));
    if (grown && t - fired > every) {
      var n = leaves[Math.floor(Math.random() * leaves.length)];
      if (n) pulses.push({ node: n, u: 0 });
      fired = t;
    }
    pulses = pulses.filter(function (s) {
      s.u += dt / 700;
      if (s.u < 1) return true;
      s.node = s.node.up; s.node.flash = t; s.u = 0;
      return !!s.node.up;
    });
  }

  function frame(t) {
    raf = requestAnimationFrame(frame);
    if (!born) born = t;
    if (t - last < 33) return;  // about 30 frames a second
    var dt = Math.min(t - last, 100);
    last = t;
    if (live) settle();
    glide();
    if (!still) {
      if ((!hover || focus) && !drag && !held) angle += dt * .00004;  // a full turn in about 2.5 minutes
      if (t - born > 3000) grown = true;
      signals(t, dt);
      if (held && moved) burst(held);
      spreadBursts(t, dt);
    }
    draw(t);
    if (still && !live) stop();
  }
  function start() { if ((!still || live) && !calm && !raf && !document.hidden) raf = requestAnimationFrame(frame); }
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

  // Dragging turns and tilts, the wheel or a pinch zooms toward the pointer, and Reset
  // puts the view back. These are the reader's own moves, so they work when still too.
  function redraw() { if (nodes && !raf) draw(last); }

  // Put a dragged node under the pointer, at the depth it already had.
  function pull(n, at) {
    var x = (at[0] - panX) / n.k, y = (at[1] - panY) / n.k;
    var c = Math.cos(angle), s = Math.sin(angle), ct = Math.cos(tilt), st = Math.sin(tilt);
    var z0 = n.cz * ct - y * st;
    n.y = y * ct + n.cz * st; n.x = x * c + z0 * s; n.z = z0 * c - x * s;
  }
  function changed() { reset.disabled = false; gliding = 0; setHover(null); redraw(); }
  function zoomBy(f, x, y) {
    var z = Math.max(.3, Math.min(5, zoom * f));
    f = z / zoom; zoom = z;
    panX = x - (x - panX) * f; panY = y - (y - panY) * f;  // x, y: from the middle of the canvas
    changed();
  }
  function fromMiddle(e) {
    var r = canvas.getBoundingClientRect();
    return [e.clientX - r.left - W / 2, e.clientY - r.top - H / 2];
  }
  // Two fingers: how far apart they are and the point midway between them.
  function pinch() {
    var p = Object.keys(touches).map(function (i) { return touches[i]; });
    if (p.length < 2) return null;
    var mid = fromMiddle({ clientX: (p[0].clientX + p[1].clientX) / 2, clientY: (p[0].clientY + p[1].clientY) / 2 });
    return { apart: Math.hypot(p[0].clientX - p[1].clientX, p[0].clientY - p[1].clientY), x: mid[0], y: mid[1] };
  }
  var stage = canvas.parentNode;
  stage.addEventListener("pointerdown", function (e) {
    moved = false;
    if (e.button || e.target.closest(FRONT)) return;
    var n = nodeAt(e);
    touches[e.pointerId] = e;
    if (Object.keys(touches).length > 1) held = null;  // a second finger: pinch instead
    else held = n;
    drag = { x: e.clientX, y: e.clientY };
  });
  addEventListener("pointermove", function (e) {
    if (!drag || !touches[e.pointerId]) return;
    var before = pinch();
    touches[e.pointerId] = e;
    if (before) {
      moved = true; held = null;
      var now = pinch();
      panX += now.x - before.x; panY += now.y - before.y;  // the graph follows the fingers
      zoomBy(now.apart / (before.apart || 1), now.x, now.y);
      return;
    }
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!moved && Math.hypot(dx, dy) < 5) return;  // a click, not a drag
    moved = true;
    if (held) {
      pull(held, fromMiddle(e));
      if (held === focus) { offX = fromMiddle(e)[0]; offY = fromMiddle(e)[1]; }  // ease back from here
      hover = held; tip.hidden = true;
      wake("drag");
      return;
    }
    angle += dx * .006;  // the side facing the reader follows the pointer
    tilt = Math.max(-1.3, Math.min(1.3, tilt + dy * .006));
    drag = { x: e.clientX, y: e.clientY };
    changed();
  });
  function release(e) {
    if (!touches[e.pointerId]) return;
    if (held) {
      var wasMoved = moved;
      held = null;
      if (wasMoved) { setHover(null); wake("back"); }
    }
    delete touches[e.pointerId];
    if (e.pointerType === "touch") setHover(null);  // no hover to leave behind, or it stops turning
    var left = Object.keys(touches)[0];
    drag = left ? { x: touches[left].clientX, y: touches[left].clientY } : null;
  }
  addEventListener("pointerup", release);
  addEventListener("pointercancel", release);
  stage.addEventListener("wheel", function (e) {
    if (e.target.closest(".graph-forces")) return;
    e.preventDefault();
    var at = fromMiddle(e);
    zoomBy(Math.exp(-e.deltaY * .0015), at[0], at[1]);
  }, { passive: false });
  document.getElementById("graph-in").addEventListener("click", function () { zoomBy(1.3, 0, 0); });
  document.getElementById("graph-out").addEventListener("click", function () { zoomBy(1 / 1.3, 0, 0); });
  reset.addEventListener("click", function () {
    close();
    angle = HOME.angle; tilt = HOME.tilt; zoom = HOME.zoom; panX = HOME.panX; panY = HOME.panY;
    reset.disabled = true;
    if (nodes) fit();
    redraw();
  });

  var cog = document.getElementById("graph-cog"), panel = document.getElementById("graph-forces");
  var sliders = panel.querySelectorAll("input[type=range]");
  function showForces() { sliders.forEach(function (i) { i.value = F[i.name]; }); }
  function openForces(open) { panel.hidden = !open; cog.setAttribute("aria-expanded", open); }
  cog.addEventListener("click", function () { showForces(); openForces(panel.hidden); });
  document.addEventListener("pointerdown", function (e) {  // a press anywhere else closes it
    if (!panel.hidden && !panel.contains(e.target) && e.target !== cog) openForces(false);
  });
  addEventListener("keydown", function (e) { if (e.key === "Escape") openForces(false); });
  function setForces(why) {
    localStorage.setItem("tcv-graph", JSON.stringify(F));
    reset.disabled = false;
    if (nodes) wake(why);
  }
  sliders.forEach(function (i) {
    i.addEventListener("input", function () { F[i.name] = +i.value; setForces("forces"); });
  });
  document.getElementById("graph-defaults").addEventListener("click", function () {
    for (var key in F) F[key] = 1;
    showForces(); setForces("defaults");
  });

  // The canvas sits behind the page, so pointer events are read from the document and
  // ignored over anything in front of it.
  var FRONT = "a, button, input, summary, nav, header, footer, h1, h2, p, li, .stats span, .recent, .graph-controls, .graph-forces, .graph-card";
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
  var pointer = null;
  function placeTip() {
    var box = canvas.getBoundingClientRect();
    tip.style.left = Math.max(8, Math.min(hover.sx + box.left + 12, W - tip.offsetWidth - 8)) + "px";
    tip.style.top = (hover.sy + box.top + 14) + "px";
  }
  function setHover(n, quiet) {
    hover = n;
    document.body.style.cursor = n ? "pointer" : "";
    tip.hidden = !n || n === focus;
    if (!tip.hidden) {
      tip.textContent = n.label;
      placeTip();
    }
    if (!quiet) redraw();
  }
  document.addEventListener("pointermove", function (e) {
    pointer = e.pointerType === "touch" ? null : { x: e.clientX, y: e.clientY };
    if (drag && moved) return;
    var n = nodeAt(e);
    if (n !== hover) setHover(n);
  });
  document.addEventListener("click", function (e) {
    if (moved) return;
    var n = nodeAt(e);
    if (!n) {  // a click elsewhere puts the card away
      if (focus && !card.contains(e.target) && !e.target.closest(".graph-controls, .graph-forces")) close();
      return;
    }
    if (e.metaKey || e.ctrlKey) window.open(n.url); else open(n);
  });
  card.querySelector("button").addEventListener("click", close);
  addEventListener("keydown", function (e) { if (e.key === "Escape" && focus) close(); });
})();
