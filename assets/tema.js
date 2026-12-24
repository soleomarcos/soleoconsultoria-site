/* Modo claro e escuro e medida das faixas presas no topo (cabeçalho, cotações, aula). O modo inicial é escolhido no <head>. */
(function () {
  "use strict";
  var d = document,
    r = d.documentElement;
  function lido() {
    try {
      return localStorage.getItem("tema");
    } catch (e) {
      return null;
    }
  }
  function muda(m) {
    if (r.dataset.tema === m) return;
    r.dataset.tema = m;
    d.dispatchEvent(new Event("tema"));
  }
  d.addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest(".tm15")) return;
    var m = r.dataset.tema === "escuro" ? "claro" : "escuro";
    muda(m);
    try {
      localStorage.setItem("tema", m);
    } catch (x) {}
    if (window.gtag) window.gtag("event", "tema", { modo: m });
  });
  matchMedia("(prefers-color-scheme:dark)").addEventListener(
    "change",
    function (e) {
      if (!lido()) muda(e.matches ? "escuro" : "claro");
    },
  );
  var p = [
    ["--topo", d.querySelector("header.hd8,header.top")],
    ["--faixa", d.querySelector("nav.ixf")],
    ["--aula", d.querySelector(".au15")],
  ];
  function mede() {
    p.forEach(function (x) {
      r.style.setProperty(
        x[0],
        (x[1] ? Math.floor(x[1].getBoundingClientRect().height) : 0) + "px",
      );
    });
  }
  mede();
  if (window.ResizeObserver) {
    var o = new ResizeObserver(mede);
    p.forEach(function (x) {
      if (x[1]) o.observe(x[1]);
    });
  }
})();
