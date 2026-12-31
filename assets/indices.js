/* Índices econômicos: números do dia, gráficos, widgets ao vivo, reajuste e filtro de leilões. */
(function () {
  "use strict";
  var d = document, $ = function (s, e) { return (e || d).querySelector(s); }, $$ = function (s, e) { return [].slice.call((e || d).querySelectorAll(s)); };
  var LOC = { pt: "pt-BR", "pt-pt": "pt-BR", en: "en-US", es: "es-AR" };
  function n(v, c, l) { return v.toLocaleString(LOC[l || "pt"], { minimumFractionDigits: c, maximumFractionDigits: c }); }
  function ev(a, b) { if (window.gtag) window.gtag("event", a, b); }

  /* troca os números escritos no HTML pelos do JSON, sem mudar nome, unidade nem link */
  function dia(iso, l, antigo) {
    var p = iso.split("-"), dt = new Date(+p[0], +p[1] - 1, +p[2]);
    if (/^[^\d]*\/?\d{4}$|[a-z]{3}[ \/]\d{4}$/i.test(antigo)) { var m = dt.toLocaleDateString(LOC[l], { month: "short" }).replace(".", "").slice(0, 3); return m + (l === "en" ? " " : "/") + p[0]; }
    if (l === "en") return antigo.replace(/[A-Z][a-z]{2} \d+$/, dt.toLocaleDateString("en-US", { month: "short", day: "numeric" }));
    return antigo.replace(/\d\d\/\d\d$/, p[2] + "/" + p[1]);
  }
  function preenche(J) {
    $$("[data-ix]").forEach(function (a) {
      var k = a.getAttribute("data-ix"), x = J.indices[k], c = a.closest("[data-l]"), l = c ? c.getAttribute("data-l") : "pt";
      if (!x) return;
      var v = $(".v", a), i = $("i", a), q = $(".d", a), cs = k === "desemprego" ? 1 : 2;
      v.textContent = v.textContent.replace(/[\d.,]+/, n(x.valor, cs, l));
      if (x.variacao !== null) {
        var z = +x.variacao.toFixed(cs);
        i.textContent = z === 0 ? (l === "en" ? "unchanged" : l === "es" ? "sin cambio" : "estável") : (z > 0 ? "▲ " : "▼ ") + n(Math.abs(z), cs, l) + (x.variacao_tipo === "pct" ? "%" : l === "en" ? " pp" : " p.p.");
      }
      if (q) q.textContent = dia(x.data, l, q.textContent);
    });
    d.dispatchEvent(new CustomEvent("indices", { detail: J.indices }));
    $$("div[data-g]").forEach(function (g) { var x = J.indices[g.getAttribute("data-g")]; if (x && x.serie.length > 2) grafico(g, x.serie); });
  }

  /* gráfico de linha com leitura ao passar o mouse, tocar ou usar as setas */
  function grafico(g, s) {
    var W = Math.max(240, g.clientWidth), H = 132, pd = 18, pe = 6, f = g.getAttribute("data-f"), c = +g.getAttribute("data-c"), pre = g.getAttribute("data-p"), un = g.getAttribute("data-u");
    var t = s.map(function (p) { return +new Date(p[0]); }), y = s.map(function (p) { return p[1]; });
    var a = Math.min.apply(0, y), b = Math.max.apply(0, y), t0 = t[0], t1 = t[t.length - 1], deg = /selic|cdi/.test(g.getAttribute("data-g"));
    if (a === b) { a -= 1; b += 1; }
    function X(i) { return pe + (t[i] - t0) / (t1 - t0) * (W - 2 * pe); }
    function Y(v) { return 8 + (b - v) / (b - a) * (H - 8 - pd - 8); }
    var L = "M" + s.map(function (p, i) { return (deg && i ? X(i).toFixed(1) + " " + Y(y[i - 1]).toFixed(1) + "L" : "") + X(i).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L");
    function dt(i) { var p = s[i][0].split("-"); return /[ds]/.test(f) ? p[2] + "/" + p[1] + "/" + p[0] : ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"][+p[1] - 1] + "/" + p[0]; }
    function val(i) { return pre + n(y[i], c) + un; }
    var u = s.length - 1;
    g.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" tabindex="0" aria-label="De ' + dt(0) + " (" + val(0) + ") a " + dt(u) + " (" + val(u) + ')"><line x1="0" x2="' + W + '" y1="' + (H - pd) + '" y2="' + (H - pd) + '" stroke="var(--lin)"/>' +
      '<path d="' + L + "L" + X(u) + " " + (H - pd) + "L" + X(0) + " " + (H - pd) + 'Z" fill="#c89f54" opacity=".14"/><path d="' + L + '" fill="none" stroke="var(--tf)" stroke-width="2" stroke-linejoin="round"/>' +
      '<line class="h" y1="4" y2="' + (H - pd) + '" stroke="var(--lin2)" visibility="hidden"/><circle class="p" r="4.5" cx="' + X(u) + '" cy="' + Y(y[u]) + '" fill="var(--tf)" stroke="var(--sup)" stroke-width="2"/>' +
      '<text x="0" y="' + (H - 3) + '" font-size="12" fill="var(--t2)">' + dt(0) + '</text><text x="' + W + '" y="' + (H - 3) + '" font-size="12" fill="var(--t2)" text-anchor="end">' + dt(u) + "</text></svg><div class=\"tip\" hidden></div>";
    var sv = $("svg", g), h = $(".h", g), p = $(".p", g), tip = $(".tip", g), at = u;
    function vai(i) {
      at = i; h.setAttribute("x1", X(i)); h.setAttribute("x2", X(i)); h.setAttribute("visibility", "visible"); p.setAttribute("cx", X(i)); p.setAttribute("cy", Y(y[i]));
      tip.hidden = false; tip.textContent = dt(i) + ": " + val(i); tip.style.left = Math.max(0, Math.min(g.clientWidth - tip.offsetWidth, X(i) - tip.offsetWidth / 2)) + "px";
    }
    function sai() { h.setAttribute("visibility", "hidden"); tip.hidden = true; p.setAttribute("cx", X(u)); p.setAttribute("cy", Y(y[u])); at = u; }
    sv.addEventListener("pointermove", function (e) { var r = sv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W, m = 0; for (var i = 1; i <= u; i++) if (Math.abs(X(i) - x) < Math.abs(X(m) - x)) m = i; vai(m); });
    sv.addEventListener("pointerleave", sai); sv.addEventListener("blur", sai);
    sv.addEventListener("keydown", function (e) { var k = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (k) { e.preventDefault(); vai(Math.max(0, Math.min(u, at + k))); } });
  }
  if ($("[data-ix],div[data-g]")) fetch("/dados/indices.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(preenche).catch(function () {});


  /* widgets do TradingView: só carregam quando chegam perto da tela */
  function monta(e) {
    var w = d.createElement("div"), s = d.createElement("script");
    w.className = "tradingview-widget-container"; w.innerHTML = '<div class="tradingview-widget-container__widget"></div>';
    s.src = "https://s3.tradingview.com/external-embedding/embed-widget-" + e.getAttribute("data-tv") + ".js"; s.async = true; s.text = e.getAttribute("data-cfg").replace(/"colorTheme": ?"light"/, d.documentElement.dataset.tema === "escuro" ? '"colorTheme":"dark"' : '"colorTheme":"light"').replace(/#0b1d40/gi, d.documentElement.dataset.tema === "escuro" ? "#dcbb7f" : "#0b1d40"); e.setAttribute("data-ok", "");
    w.appendChild(s); e.textContent = ""; e.appendChild(w);
  }
  d.addEventListener("tema", function () { $$("[data-tv][data-ok]").forEach(monta); });
  var tv = $$("[data-tv]");
  if (tv.length) {
    if (!("IntersectionObserver" in window)) tv.forEach(monta);
    else { var io = new IntersectionObserver(function (L) { L.forEach(function (x) { if (x.isIntersecting) { io.unobserve(x.target); monta(x.target); } }); }, { rootMargin: "250px" }); tv.forEach(function (e) { io.observe(e); }); }
  }

  /* ativo escolhido em um widget: gráfico na nossa página e link da bolsa */
  var A = $("#ativo"), sy = new URLSearchParams(location.search).get("tvwidgetsymbol");
  if (A && sy && /^[\w.]+:[\w.!]+$/.test(sy)) {
    var p = sy.split(":"), cod = p[1], F = [];
    if (p[0] === "BMFBOVESPA") F.push(["Abrir na fonte: B3", /!$/.test(cod) ? "https://www.b3.com.br/pt_br/market-data-e-indices/servicos-de-dados/market-data/cotacoes/" : "https://www.b3.com.br/pt_br/market-data-e-indices/servicos-de-dados/market-data/cotacoes/"]);
    if (p[0] === "NASDAQ") F.push(["Abrir na fonte: Nasdaq", "https://www.nasdaq.com/market-activity/stocks/" + cod.toLowerCase()]);
    if (/USDBRL|EURBRL/.test(cod)) F.push(["Cotação oficial: Banco Central", "https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes"]);
    F.push(["Ver no TradingView", "https://br.tradingview.com/symbols/" + p[0] + "-" + encodeURIComponent(cod) + "/"]);
    A.hidden = false; $("h2", A).textContent = "Gráfico: " + cod.replace("1!", " (contrato futuro)");
    var b = $(".alvo", A); b.setAttribute("data-tv", "symbol-overview");
    b.setAttribute("data-cfg", JSON.stringify({ symbols: [[cod, sy + "|12M"]], locale: "br", colorTheme: "light", isTransparent: true, width: "100%", height: 460, chartType: "area", lineColor: "#0b1d40", topColor: "rgba(200,159,84,0.3)", bottomColor: "rgba(200,159,84,0)", dateRanges: ["1d|1", "1m|30", "3m|60", "12m|1D", "60m|1W"] }));
    F.forEach(function (x) { var a = d.createElement("a"); a.className = "ixb"; a.target = "_blank"; a.rel = "noopener"; a.href = x[1]; a.textContent = x[0]; $(".lk", A).appendChild(a); });
    monta(b); A.scrollIntoView(); ev("indice_ativo", { ativo: sy });
  }

  /* reajuste de contrato */
  var R = $("#ixr");
  if (R) R.addEventListener("submit", function (e) {
    e.preventDefault();
    var t = R.v.value.replace(/[^\d.,]/g, ""), v = parseFloat(/,\d{1,2}$/.test(t) ? t.replace(/\./g, "").replace(",", ".") : /\.\d{1,2}$/.test(t) ? t.replace(/,/g, "") : t.replace(/[.,]/g, "")), i = +R.i.value, o = $("output", R);
    if (!(v > 0)) { o.textContent = "Informe um valor maior que zero, como 5.000,00."; R.v.focus(); return; }
    o.textContent = "De R$ " + n(v, 2) + " para R$ " + n(v * (1 + i / 100), 2) + ", um aumento de R$ " + n(v * i / 100, 2) + ".";
    ev("indice_reajuste", {});
  });

  /* leilões: busca, estado, tipo e prazo */
  var O = $("#ixo");
  if (O) {
    var li = $$("li", O), inp = $("input", O), uf = $("select", O), mais = $(".mais", O), tipo = "", lim = 12, sem = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); };
    var agora = new Date(Date.now() - 108e5).toISOString().slice(0, 16);
    li = li.filter(function (x) { if (x.getAttribute("data-fim") > agora) return true; x.remove(); return false; });
    var filtra = function () {
      var q = sem(inp.value.trim()), c = 0;
      li.forEach(function (x) { var ok = (!tipo || x.getAttribute("data-t") === tipo) && (!uf.value || x.getAttribute("data-uf") === uf.value) && (!q || sem(x.textContent).indexOf(q) >= 0); if (ok) c++; x.hidden = !ok || c > lim; });
      $(".ct", O).textContent = c ? c + (c === 1 ? " leilão com proposta aberta" : " leilões com proposta aberta") : "Nenhum leilão com esse filtro. Tente outro estado ou outra palavra.";
      mais.hidden = c <= lim;
    };
    inp.addEventListener("input", function () { lim = 12; filtra(); }); uf.addEventListener("change", function () { lim = 12; filtra(); });
    $$(".ch button", O).forEach(function (b) { b.addEventListener("click", function () { $(".ch .on", O).classList.remove("on"); b.classList.add("on"); tipo = b.getAttribute("data-f"); lim = 12; filtra(); }); });
    mais.addEventListener("click", function () { lim += 24; filtra(); });
    filtra();
  }

  /* agenda: some o que já passou */
  var hoje = new Date(Date.now() - 108e5).toISOString().slice(0, 10);
  $$("[data-dia]").forEach(function (x) { if (x.getAttribute("data-dia") < hoje) x.remove(); });

  /* licitações: um arquivo por setor, filtro por estado e palavra */
  var P = $("#ixli");
  if (P) {
    var bs = $$(".ixls button"), ul = $("ul", P), ip = $("input", P), es = $("select", P), mb = $(".mais", P), ct = $(".ct", P), h = $("#lista"), dados = [], lm = 12;
    var sa = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); };
    var cria = function (t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
    var cartaoL = function (x) {
      var l = cria("li"), a = cria("a"), p = cria("p"), k = cria("p", "k"), f = x.f;
      a.href = "https://pncp.gov.br/app/editais/" + x.l; a.target = "_blank"; a.rel = "noopener"; a.append(cria("b", "", x.t));
      p.append(cria("span", "", x.o), cria("span", "", x.c + ", " + x.u));
      k.append(cria("span", "", "Propostas até " + f.slice(8, 10) + "/" + f.slice(5, 7) + "/" + f.slice(0, 4) + ", " + (+f.slice(11, 13)) + "h" + f.slice(14, 16)));
      if (x.v) k.append(cria("span", "", "Valor estimado: R$ " + n(x.v, 0)));
      l.append(a, p, k); return l;
    };
    var pinta = function () {
      var q = sa(ip.value.trim()), r = dados.filter(function (x) { return (!es.value || x.u === es.value) && (!q || sa(x.t + " " + x.o + " " + x.c).indexOf(q) >= 0); });
      ul.replaceChildren.apply(ul, r.slice(0, lm).map(cartaoL));
      ct.textContent = r.length ? r.length + (r.length === 1 ? " edital na lista" : " editais na lista, por ordem de prazo") : "Nenhum edital com esse filtro. Tente outro estado, outra palavra ou outro setor.";
      mb.hidden = r.length <= lm;
    };
    var abre = function (k, foco) {
      var b = bs.filter(function (x) { return x.getAttribute("data-s") === k; })[0]; if (!b) return;
      bs.forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      fetch("/dados/licitacoes/" + k + ".json?v=" + encodeURIComponent(P.getAttribute("data-v"))).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (J) {
        if (b.getAttribute("aria-pressed") !== "true") return;
        var ag = new Date(Date.now() - 108e5).toISOString().slice(0, 16);
        dados = J.filter(function (x) { return x.f > ag; }); lm = 12;
        h.textContent = "Editais abertos: " + $("b", b).textContent; pinta();
        if (foco) { h.focus({ preventScroll: true }); h.scrollIntoView({ block: "start" }); history.replaceState(null, "", "#" + k); ev("licitacoes_setor", { setor: k }); }
      }).catch(function () { ct.textContent = "Não foi possível carregar a lista agora. Tente de novo em alguns instantes."; });
    };
    bs.forEach(function (b) { b.addEventListener("click", function () { abre(b.getAttribute("data-s"), true); }); });
    ip.addEventListener("input", function () { lm = 12; pinta(); }); es.addEventListener("change", function () { lm = 12; pinta(); });
    mb.addEventListener("click", function () { lm += 24; pinta(); });
    var ini = location.hash.slice(1); abre(bs.some(function (b) { return b.getAttribute("data-s") === ini; }) ? ini : bs[0].getAttribute("data-s"), false);
  }
})();
