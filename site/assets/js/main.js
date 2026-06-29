/* L'Autre Paradis — interactions (vanilla, léger, accessible) */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- Header condensé au scroll ---- */
  var header = document.querySelector(".site-header");
  var pill = document.querySelector(".book-pill");
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("is-scrolled", y > 40);
    if (pill) pill.classList.toggle("is-visible", y > 600);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---- Navigation mobile ---- */
  var toggle = document.querySelector(".nav-toggle");
  var overlay = document.querySelector(".nav-overlay");
  function closeNav() { document.body.classList.remove("nav-open"); if (toggle) toggle.setAttribute("aria-expanded", "false"); }
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  if (overlay) overlay.addEventListener("click", closeNav);
  document.querySelectorAll(".nav-links a").forEach(function (a) { a.addEventListener("click", closeNav); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeNav(); });

  /* ---- Reveal au scroll ---- */
  var revealEls = document.querySelectorAll("[data-reveal]");
  if (reduce || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* ---- Parallaxe douce sur éléments [data-parallax] ---- */
  if (!reduce) {
    var px = Array.prototype.slice.call(document.querySelectorAll("[data-parallax]"));
    if (px.length) {
      var ticking = false;
      function frame() {
        var vh = window.innerHeight;
        px.forEach(function (el) {
          var speed = parseFloat(el.getAttribute("data-parallax")) || 0.15;
          var rect = el.getBoundingClientRect();
          var offset = (rect.top + rect.height / 2 - vh / 2) * -speed;
          el.style.transform = "translate3d(0," + offset.toFixed(1) + "px,0)";
        });
        ticking = false;
      }
      window.addEventListener("scroll", function () {
        if (!ticking) { window.requestAnimationFrame(frame); ticking = true; }
      }, { passive: true });
      frame();
    }
  }

  /* ---- Année courante ---- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---- Formulaire de contact (mailto fallback, sans backend) ---- */
  var form = document.querySelector("form[data-mailto]");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var to = form.getAttribute("data-mailto");
      var fd = new FormData(form);
      var subject = encodeURIComponent("Demande — L'Autre Paradis · " + (fd.get("sujet") || "Contact"));
      var lines = [];
      fd.forEach(function (v, k) { if (k !== "sujet") lines.push(k.charAt(0).toUpperCase() + k.slice(1) + " : " + v); });
      var body = encodeURIComponent(lines.join("\n"));
      window.location.href = "mailto:" + to + "?subject=" + subject + "&body=" + body;
      var note = form.querySelector(".form-note");
      if (note) note.hidden = false;
    });
  }
})();
