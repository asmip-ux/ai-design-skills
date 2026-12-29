/* Motion kit: dependency-free. Load in <head> (no defer) after motion.css.
   Content stays visible if this file fails to load or the visitor prefers reduced motion. */
(function () {
  "use strict";
  var root = document.documentElement;
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!calm && "IntersectionObserver" in window) root.classList.add("motion-on");
  var moving = root.classList.contains("motion-on");

  function all(sel, el) { return Array.prototype.slice.call((el || document).querySelectorAll(sel)); }

  function watch(items, fn, options) {
    if (!("IntersectionObserver" in window)) { items.forEach(fn); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { fn(e.target); io.unobserve(e.target); }
      });
    }, options || { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (i) { io.observe(i); });
  }

  /* <h1 data-split>: words rise one after another. Inline tags inside are kept. */
  function split(el) {
    var n = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 1) return walk(child);
        if (child.nodeType !== 3 || !child.textContent.trim()) return;
        var frag = document.createDocumentFragment();
        child.textContent.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (/^\s+$/.test(part)) return frag.appendChild(document.createTextNode(" "));
          var s = document.createElement("span");
          s.className = "word";
          s.style.setProperty("--i", n++);
          s.textContent = part;
          frag.appendChild(s);
        });
        node.replaceChild(frag, child);
      });
    })(el);
  }

  function reveals() {
    all("[data-stagger]").forEach(function (group) {
      Array.prototype.slice.call(group.children).forEach(function (child, i) {
        if (!child.hasAttribute("data-reveal")) child.setAttribute("data-reveal", "");
        child.style.setProperty("--d", (i * 90) + "ms");
      });
    });
    if (!moving) return;
    all("[data-split]").forEach(split);
    watch(all("[data-reveal],[data-split]"), function (el) { el.classList.add("is-in"); });
  }

  /* <span data-count="94" data-suffix="%">94%</span>. Real numbers only. */
  function counters() {
    if (!moving) return;
    watch(all("[data-count]"), function (el) {
      var end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || "", start = null;
      var places = (el.dataset.count.split(".")[1] || "").length;
      function tick(t) {
        if (start === null) start = t;
        var p = Math.min((t - start) / 1100, 1);
        el.textContent = (end * (1 - Math.pow(1 - p, 3))).toFixed(places) + suffix;
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }

  /* Scroll story: [data-story] holds [data-story-screen] items and [data-story-step] blocks. */
  function stories() {
    all("[data-story]").forEach(function (story) {
      var screens = all("[data-story-screen]", story), steps = all("[data-story-step]", story);
      function show(i) {
        screens.forEach(function (s, n) { s.classList.toggle("is-active", n === i); });
        steps.forEach(function (s, n) { s.classList.toggle("is-active", n === i); });
      }
      show(0);
      if (!("IntersectionObserver" in window)) return;
      // On phones the sticky media covers the top half, so watch a lower band.
      var phone = window.matchMedia("(max-width: 800px)").matches;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) show(steps.indexOf(e.target)); });
      }, { rootMargin: phone ? "-70% 0px -25% 0px" : "-50% 0px -45% 0px" });
      steps.forEach(function (s) { io.observe(s); });
    });
  }

  /* Tabs: [data-tabs] > [role=tablist] > [role=tab][aria-controls] + [role=tabpanel][id] */
  function tabs() {
    all("[data-tabs]").forEach(function (box) {
      var list = all('[role="tab"]', box);
      function pick(tab, focus) {
        list.forEach(function (t) {
          var on = t === tab, panel = document.getElementById(t.getAttribute("aria-controls"));
          t.setAttribute("aria-selected", on);
          t.tabIndex = on ? 0 : -1;
          if (panel) panel.hidden = !on;
        });
        if (focus) tab.focus();
      }
      list.forEach(function (t, i) {
        t.addEventListener("click", function () { pick(t); });
        t.addEventListener("keydown", function (e) {
          var step = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
          if (step) { e.preventDefault(); pick(list[(i + step + list.length) % list.length], true); }
        });
      });
      if (list.length) pick(list[0]);
    });
  }

  /* Before and after: [data-compare] with an <input type="range"> inside */
  function compare() {
    all("[data-compare]").forEach(function (box) {
      var input = box.querySelector('input[type="range"]');
      if (!input) return;
      function set() { box.style.setProperty("--pos", input.value + "%"); }
      input.addEventListener("input", set);
      set();
    });
  }

  /* Endless strip: [data-marquee] > .marquee-track, plus optional [data-marquee-toggle] button */
  function marquees() {
    all("[data-marquee]").forEach(function (box) {
      var track = box.querySelector(".marquee-track"), button = box.querySelector("[data-marquee-toggle]");
      if (!track) return;
      if (!moving) { if (button) button.hidden = true; return; }
      Array.prototype.slice.call(track.children).forEach(function (child) {
        var copy = child.cloneNode(true);
        copy.setAttribute("aria-hidden", "true");
        all("a,button", copy).concat(copy).forEach(function (f) { f.tabIndex = -1; });
        track.appendChild(copy);
      });
      box.classList.add("is-running");
      if (button) button.addEventListener("click", function () {
        var paused = box.classList.toggle("is-paused");
        button.setAttribute("aria-pressed", paused);
        button.textContent = paused ? "Play" : "Pause";
      });
    });
  }

  /* Header state and light parallax: [data-header], [data-parallax="0.08"] */
  function scrolling() {
    var header = document.querySelector("[data-header]");
    var layers = moving ? all("[data-parallax]") : [];
    var queued = false;
    function measure() { if (header) root.style.setProperty("--header-h", header.offsetHeight + "px"); }
    measure();
    window.addEventListener("resize", measure);
    function update() {
      queued = false;
      if (header) header.classList.toggle("is-scrolled", window.scrollY > 12);
      layers.forEach(function (el) {
        var r = el.parentElement.getBoundingClientRect();
        var offset = (r.top + r.height / 2 - window.innerHeight / 2) * -parseFloat(el.dataset.parallax);
        el.style.translate = "0 " + offset.toFixed(1) + "px";
      });
    }
    window.addEventListener("scroll", function () {
      if (!queued) { queued = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  function start() { reveals(); counters(); stories(); tabs(); compare(); marquees(); scrolling(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
