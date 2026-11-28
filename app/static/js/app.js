/* WEBDEV CLASSROOM LAB — interaksi dasar Fase 1 */

(function () {
  "use strict";

  function initIcons() {
    if (window.lucide && typeof window.lucide.createIcons === "function") {
      window.lucide.createIcons();
    }
  }

  function initNavigation() {
    var toggle = document.getElementById("menu-toggle");
    var backdrop = document.getElementById("sidebar-backdrop");

    if (toggle) {
      toggle.addEventListener("click", function () {
        document.body.classList.toggle("nav-open");
      });
    }

    if (backdrop) {
      backdrop.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
      });
    }

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        document.body.classList.remove("nav-open");
      }
    });
  }

  function initFlashes() {
    var flashes = document.querySelectorAll(".flash");
    if (flashes.length === 0) return;

    window.setTimeout(function () {
      flashes.forEach(function (flash) {
        flash.style.transition = "opacity 0.3s ease";
        flash.style.opacity = "0";
        window.setTimeout(function () { flash.remove(); }, 320);
      });
    }, 6500);
  }

  document.addEventListener("DOMContentLoaded", function () {
    initIcons();
    initNavigation();
    initFlashes();
  });
})();
