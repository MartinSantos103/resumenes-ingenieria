/* Mejora progresiva opcional: el documento funciona al 100% sin JavaScript. */
(function () {
  "use strict";

  var root = document.documentElement;
  var STORAGE_KEY = "resumen_ing_theme";

  function safeGet(key) {
    try { return window.localStorage.getItem(key); } catch (_) { return null; }
  }
  function safeSet(key, val) {
    try { window.localStorage.setItem(key, val); } catch (_) {}
  }

  // 1. Modo Claro / Oscuro
  function currentTheme() {
    var explicit = root.getAttribute("data-theme");
    if (explicit === "dark" || explicit === "light") return explicit;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "dark"
      : "light";
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    var btns = document.querySelectorAll("[data-theme-toggle]");
    btns.forEach(function (b) {
      var compact = b.getAttribute("data-compact") === "true";
      if (compact) {
        b.textContent = theme === "dark" ? "☀️" : "🌙";
      } else {
        b.textContent = theme === "dark" ? "☀️ Claro" : "🌙 Oscuro";
      }
      b.setAttribute("aria-label", theme === "dark" ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
    });
  }

  var saved = safeGet(STORAGE_KEY);
  if (saved === "dark" || saved === "light") {
    applyTheme(saved);
  } else {
    applyTheme(currentTheme());
  }

  document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      applyTheme(next);
      safeSet(STORAGE_KEY, next);
    });
  });

  // 2. Cerrar drawer móvil automáticamente al navegar
  var navToggle = document.getElementById("nav-toggle");
  function closeDrawer() {
    if (navToggle) navToggle.checked = false;
  }
  document.querySelectorAll(".sidebar a[href^='#']").forEach(function (link) {
    link.addEventListener("click", closeDrawer);
  });

  // 3. Buscador en vivo (títulos + palabras clave del glosario)
  var searchInput = document.getElementById("toc-search");
  var searchResults = document.getElementById("search-results");
  var tocNav = document.getElementById("toc-nav");

  function buildSearchIndex() {
    var index = [];
    document.querySelectorAll(".content h1[id], .content h2[id], .content h3[id], .formula-card[id], .svg-figure[id], [data-kw][id]").forEach(function (el) {
      var id = el.getAttribute("id");
      if (!id) return;
      var tag = "Tema";
      var label = "";
      if (el.hasAttribute("data-kw")) {
        tag = "Glosario";
        label = el.getAttribute("data-kw") || el.textContent.trim();
      } else if (el.classList.contains("formula-card")) {
        tag = "Fórmula";
        label = el.getAttribute("data-title") || el.textContent.trim().slice(0, 80);
      } else if (el.classList.contains("svg-figure")) {
        tag = "Figura";
        var cap = el.querySelector("figcaption");
        label = cap ? cap.textContent.trim() : id;
      } else {
        if (id.indexOf("final-") === 0) tag = "Final";
        else if (id.indexOf("ej-") === 0) tag = "Ejercicio";
        label = el.textContent.trim();
      }
      index.push({
        id: id,
        tag: tag,
        label: label,
        norm: (label + " " + id).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      });
    });
    return index;
  }

  if (searchInput && searchResults && tocNav) {
    var searchIndex = buildSearchIndex();
    searchInput.addEventListener("input", function () {
      var q = searchInput.value.trim().toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
      if (!q) {
        searchResults.innerHTML = "";
        searchResults.hidden = true;
        tocNav.hidden = false;
        return;
      }
      var terms = q.split(/\s+/).filter(Boolean);
      var hits = searchIndex.filter(function (item) {
        return terms.every(function (t) { return item.norm.indexOf(t) !== -1; });
      }).slice(0, 25);

      tocNav.hidden = true;
      searchResults.hidden = false;
      if (hits.length === 0) {
        searchResults.innerHTML = '<div style="padding:6px 8px;color:var(--text-muted)">Sin coincidencias.</div>';
        return;
      }
      searchResults.innerHTML = hits.map(function (h) {
        var safeLabel = h.label.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
        return '<a href="#' + h.id + '"><span class="search-tag">[' + h.tag + ']</span>' + safeLabel + "</a>";
      }).join("");

      searchResults.querySelectorAll("a").forEach(function (a) {
        a.addEventListener("click", closeDrawer);
      });
    });
  }

  // 4. Botón "Expandir / Contraer soluciones"
  var toggleSolBtn = document.getElementById("toggle-solutions-btn");
  if (toggleSolBtn) {
    var allExpanded = false;
    toggleSolBtn.addEventListener("click", function () {
      allExpanded = !allExpanded;
      document.querySelectorAll("details.solucion").forEach(function (d) {
        d.open = allExpanded;
      });
      toggleSolBtn.textContent = allExpanded ? "🙈 Ocultar resoluciones" : "👁️ Abrir resoluciones";
    });
  }

  // 5. Botón flotante "↩ Volver" tras saltos de referencias cruzadas
  var backBtn = document.getElementById("jump-back-btn");
  var jumpStack = [];

  function refreshBackBtn() {
    if (!backBtn) return;
    backBtn.hidden = jumpStack.length === 0;
  }

  document.addEventListener("click", function (ev) {
    var link = ev.target && ev.target.closest ? ev.target.closest("a[href^='#']") : null;
    if (!link) return;
    // Registrar salto únicamente cuando proviene del cuerpo principal o del buscador
    var href = link.getAttribute("href");
    if (!href || href.length < 2) return;
    var targetEl = document.getElementById(href.slice(1));
    if (!targetEl) return;

    var fromY = window.scrollY || window.pageYOffset || 0;
    jumpStack.push({ y: fromY, fromHash: window.location.hash || "" });
    if (jumpStack.length > 30) jumpStack.shift();
    refreshBackBtn();
  });

  if (backBtn) {
    backBtn.addEventListener("click", function () {
      var prev = jumpStack.pop();
      refreshBackBtn();
      if (!prev) return;
      window.scrollTo({ top: prev.y, behavior: "smooth" });
    });
  }
})();
