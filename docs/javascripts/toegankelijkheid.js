// Toegankelijkheid: het zoekvenster van het thema (role="dialog") krijgt een naam voor schermlezers.
(function () {
  function label() {
    var zoek = document.querySelector('.md-search[role="dialog"]');
    if (zoek && !zoek.hasAttribute("aria-label")) {
      zoek.setAttribute("aria-label", document.documentElement.lang === "en" ? "Search" : "Zoeken");
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", label);
  else label();
})();
