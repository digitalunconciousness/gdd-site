// The search page's only script of our own: show the search box once Pagefind's components have
// loaded, or say plainly that it failed. Everything else on the site works without JavaScript.
(function () {
  "use strict";
  var status = document.getElementById("search-status");
  var box = document.getElementById("search");
  if (!status || !box) return;

  function ready() {
    box.hidden = false;
    status.textContent = "";
  }
  function failed() {
    status.textContent = "Search couldn't load. Every entry is still listed under Log and Repairs.";
    status.classList.add("error");
  }

  window.addEventListener("error", function (e) {
    if (e.target && e.target.src && e.target.src.indexOf("/pagefind/") !== -1) failed();
  }, true);

  document.addEventListener("DOMContentLoaded", function () {
    if (!window.customElements) { failed(); return; }
    var timer = setTimeout(failed, 10000);
    customElements.whenDefined("pagefind-results").then(function () {
      clearTimeout(timer);
      ready();
    });
  });
})();
