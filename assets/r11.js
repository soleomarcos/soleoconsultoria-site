/* Rodada 11: comportamento do menu lateral, WhatsApp, convite do boletim, filtros e busca. */
(function () {
  "use strict";
  var d = document, w = window, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var DIA = 864e5, P = location.pathname, pt = !/^\/(en|es|pt-pt)\//.test(P);
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function ev(n, p) { if (w.gtag) w.gtag("event", n, p || {}); }
  function norm(s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function digitando() { var a = d.activeElement; return a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && a.type !== "checkbox"; }

  /* ---- WhatsApp: balão aparece uma vez e, fechado, some por 7 dias ---- */
  var bal = $(".bal11");
  if (bal) {
    if (Date.now() - (+get("s11_bal") || 0) > 7 * DIA) setTimeout(function () { bal.classList.add("v"); }, 3500);
    $("button", bal).addEventListener("click", function () { bal.classList.remove("v"); set("s11_bal", Date.now()); });
  }

  /* ---- anúncio bloqueado pelo navegador: não deixa espaço vazio ---- */
  w.addEventListener("load", function () { setTimeout(function () { var q = w.adsbygoogle; if ($(".ad") && !(q && q.loaded)) d.documentElement.classList.add("semad11"); }, 2500); });

  /* ---- leitura: progresso, índice ativo, páginas lidas ---- */
  var art = $("main.g11 > article"), prof = 0;
  if (art) {
    var bar = d.createElement("div"); bar.className = "pg11"; bar.setAttribute("aria-hidden", "true"); d.body.appendChild(bar);
    var ln = $$(".toc11 a"), alvos = ln.map(function (a) { return d.getElementById(decodeURIComponent(a.hash.slice(1))); }), at = -1, tk = false, lido = false;
    var rola = function () {
      tk = false;
      var r = art.getBoundingClientRect(), f = Math.min(1, Math.max(0, (innerHeight * .6 - r.top) / r.height)), c = -1;
      bar.style.transform = "scaleX(" + f + ")";
      if (f > .75 && !lido) {
        lido = true; ev("leitura_75", { page_path: P });
        var l = JSON.parse(get("s11_lidas") || "[]"); if (l.indexOf(P) < 0) { l.push(P); set("s11_lidas", JSON.stringify(l.slice(-80))); }
      }
      alvos.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < 130) c = i; });
      if (c !== at) {
        if (ln[at]) { ln[at].classList.remove("on"); ln[at].removeAttribute("aria-current"); }
        at = c;
        if (ln[c]) { ln[c].classList.add("on"); ln[c].setAttribute("aria-current", "true"); var o = ln[c].closest("ol"); if (o) o.scrollTop = ln[c].offsetTop - o.offsetTop - o.clientHeight / 2; }
      }
    };
    addEventListener("scroll", function () { if (!tk) { tk = true; requestAnimationFrame(rola); } }, { passive: true });
    rola();
    $$(".tocm11 a").forEach(function (a) { a.addEventListener("click", function () { a.closest("details").open = false; }); });
  }
  try {
    var ls = JSON.parse(get("s11_lidas") || "[]");
    $$(".cont11 a[data-c11], .tr11 a").forEach(function (a) { if (ls.indexOf(a.getAttribute("href")) > -1) a.classList.add("lido11"); });
  } catch (e) {}
  d.addEventListener("click", function (e) { var a = e.target.closest("[data-c11]"); if (a) ev("continuar_lendo", { origem: a.getAttribute("data-c11"), destino: a.getAttribute("href") }); });

  /* ---- filtros (problemas e artigos) ---- */
  $$(".flt11").forEach(function (b) {
    var cx = $(b.dataset.lista), inp = $("input", b), bs = $$("button", b), st = $(".ct11", b), vz = $(".vz11"), f = "";
    if (!cx) return;
    var its = $$("[data-i], [data-r11m]", cx), tx = its.map(function (i) { return norm(i.textContent); });
    function ap() {
      var q = norm(inp.value.trim()).split(/\s+/).filter(Boolean), n = 0;
      its.forEach(function (i, x) {
        var g = i.dataset.r11m != null ? i.dataset.r11m.split(" ") : [i.closest("[data-g]").dataset.g];
        var ok = (!f || g.indexOf(f) > -1) && q.every(function (t) { return tx[x].indexOf(t) > -1; });
        i.hidden = !ok; if (ok) n++;
      });
      $$("[data-g]", cx).forEach(function (s) { s.hidden = !$("[data-i]:not([hidden])", s); });
      st.textContent = f || q.length ? n + (n === 1 ? " resultado" : " resultados") : (cx.id === "prob11" ? its.length + " respostas" : "");
      if (vz) vz.hidden = n > 0;
    }
    bs.forEach(function (x) { x.setAttribute("aria-pressed", x.classList.contains("on")); x.addEventListener("click", function () { f = x.dataset.f; bs.forEach(function (y) { y.classList.toggle("on", y === x); y.setAttribute("aria-pressed", y === x); }); ap(); if (f) ev("filtro", { tema: f }); }); });
    inp.addEventListener("input", ap);
  });

  /* ---- busca ---- */
  var res = $("#res11");
  if (res) {
    var cq = $("#bq11"), sb = $(".bs11 .ct11"), base = null, tm;
    var SIN = { demissao: "demit", demissoes: "demit", cobranca: "cobra", cobrancas: "cobra", divida: "divid", dividas: "divid", processo: "process", imposto: "tribut", impostos: "tribut", emprestimo: "credito", funcionario: "empregad", funcionarios: "empregad", sociedade: "socio" };
    var STOP = " de da do das dos e em a o as os um uma para por com no na que ";
    var busca = function (term) {
      var q = norm(term.trim()).split(/[^a-z0-9]+/).filter(function (t) { return t.length > 1 && STOP.indexOf(" " + t + " ") < 0; }).map(function (t) { t = SIN[t] || t; return t.length > 4 ? t.replace(/(oes|ais|es|s)$/, "") : t; });
      res.textContent = "";
      if (!q.length) { sb.textContent = ""; return; }
      var out = [];
      base.forEach(function (b) {
        var s = 0, ok = q.every(function (t) { var x = (b.t.indexOf(t) > -1 ? 6 : 0) + (b.d.indexOf(t) > -1 ? 2 : 0) + (b.k.indexOf(t) > -1 ? 1 : 0); s += x; return x; });
        if (ok) out.push([s, b.r]);
      });
      out.sort(function (a, b) { return b[0] - a[0]; });
      sb.textContent = out.length ? out.length + (out.length === 1 ? " resultado" : " resultados") + (out.length > 30 ? ", 30 primeiros abaixo" : "") : "Nada encontrado com esse termo. Tente uma palavra mais simples ou navegue pelas seções abaixo.";
      out.slice(0, 30).forEach(function (o) {
        var r = o[1], li = d.createElement("li"), s = d.createElement("small"), a = d.createElement("a"), p = d.createElement("p");
        s.textContent = r[3]; a.href = r[0]; a.textContent = r[1]; p.textContent = r[2]; li.append(s, a, p); res.appendChild(li);
      });
    };
    var roda = function (term) {
      if (base) return busca(term);
      fetch("/assets/busca.json").then(function (r) { return r.json(); }).then(function (j) { base = j.map(function (r) { return { r: r, t: norm(r[1]), d: norm(r[2]), k: norm(r[4]) }; }); busca(term); })
        .catch(function () { sb.textContent = "A busca não carregou. Navegue pelas seções abaixo."; });
    };
    var q0 = new URLSearchParams(location.search).get("q");
    if (q0) { cq.value = q0; roda(q0); ev("search", { search_term: q0 }); }
    cq.addEventListener("input", function () { clearTimeout(tm); tm = setTimeout(function () { roda(cq.value); }, 180); });
    $(".bs11 form").addEventListener("submit", function (e) { e.preventDefault(); roda(cq.value); history.replaceState(null, "", P + "?q=" + encodeURIComponent(cq.value)); ev("search", { search_term: cq.value }); });
  }

  /* ---- convite do boletim ----
     Abre sozinho só em página de conteúdo, depois de 40 s na página e metade da leitura
     (ou 20 s e um terço, da terceira página em diante). Fechou: 30 dias sem repetir. Inscreveu: nunca mais. */
  if (!pt) return;
  var URLN = "https://script.google.com/macros/s/AKfycbzDZl4RAbxwoZYTDowiIbuvhYfi_hbofojuKNJVtQ1KF8DND2FNuq3EN9UuxnH04R5c/exec", cx = null, antes = null;
  function cria() {
    cx = d.createElement("div"); cx.className = "nl11"; cx.setAttribute("role", "dialog"); cx.setAttribute("aria-labelledby", "nl11-t");
    cx.innerHTML = '<button type="button" class="x11" aria-label="Fechar convite">×</button><h2 id="nl11-t">O que mudou hoje para a sua empresa</h2><p>De segunda a sábado, às 7h: imposto, trabalho e contratos, com o que fazer em cada caso. No sábado, o resumo da semana. É gratuito.</p>' +
      '<form novalidate><label>E-mail<input type="email" name="email" required autocomplete="email"></label><label>Nome (opcional)<input type="text" name="nome" autocomplete="name"></label><input class="hp11" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="origem" value="popup">' +
      '<label class="ck11"><input type="checkbox" name="aceite" value="sim" required><span>Quero receber o boletim e li a <a href="/politica-de-privacidade/">Política de Privacidade</a>.</span></label><button type="submit" class="ev11">Receber o boletim</button><p class="ms11" role="status"></p></form><button type="button" class="nao11">Agora não</button>';
    d.body.appendChild(cx);
    var f = $("form", cx), m = $(".ms11", cx);
    $(".x11", cx).addEventListener("click", fecha); $(".nao11", cx).addEventListener("click", fecha);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (f.website.value) return;
      m.className = "ms11 er";
      if (!f.email.validity.valid || !f.email.value) { m.textContent = "Confira o e-mail."; f.email.focus(); return; }
      if (!f.aceite.checked) { m.textContent = "Marque a autorização para receber o boletim."; f.aceite.focus(); return; }
      var b = $(".ev11", cx); b.disabled = true; b.textContent = "Enviando…"; m.textContent = "";
      fetch(URLN, { method: "POST", mode: "no-cors", body: new URLSearchParams(new FormData(f)) }).then(function () {
        set("s11_nl", "ok"); ev("generate_lead", { method: "newsletter", origem: "popup" });
        f.innerHTML = '<p class="ms11 ok" role="status" tabindex="-1">Quase lá. Enviamos um e-mail para você confirmar a inscrição. Se não chegar em alguns minutos, veja a caixa de spam.</p>';
        $(".nao11", cx).textContent = "Fechar"; $(".ms11", cx).focus();
      }).catch(function () { b.disabled = false; b.textContent = "Receber o boletim"; m.className = "ms11 er"; m.textContent = "Não foi possível enviar agora. Tente de novo em alguns minutos."; });
    });
  }
  function abre(manual) {
    if (!cx) cria();
    antes = manual ? d.activeElement : null;
    requestAnimationFrame(function () { cx.classList.add("v"); if (manual) setTimeout(function () { var i = $("input[type=email]", cx); if (i) i.focus(); }, 60); });
    ev("newsletter_convite", { modo: manual ? "botao" : "automatico" });
  }
  function fecha() { cx.classList.remove("v"); if (get("s11_nl") !== "ok") set("s11_nl", Date.now()); if (antes) antes.focus(); }
  d.addEventListener("keydown", function (e) { if (e.key === "Escape" && cx && cx.classList.contains("v")) fecha(); });
  $$("[data-nl11]").forEach(function (b) { b.addEventListener("click", function () { abre(true); }); });

  var st = get("s11_nl");
  if (st === "ok" || Date.now() - (+st || 0) < 30 * DIA || !$("main") || /^\/(boletim\/|politica-de-privacidade\/|mapa-do-site\/|404)$/.test(P) || $("form.nl-form")) return;
  var n = 0; try { n = (+sessionStorage.getItem("s11_n") || 0) + 1; sessionStorage.setItem("s11_n", n); } catch (e) {}
  var seg = 0, rel = setInterval(function () {
    if (d.hidden) return;
    seg++;
    var h = d.documentElement; prof = Math.max(prof, (h.scrollTop + innerHeight * .5) / h.scrollHeight);
    if (((seg >= 40 && prof > .45) || (n >= 3 && seg >= 20 && prof > .3)) && !digitando() && !$(".hd8.open") && !$(".tray.show")) { clearInterval(rel); if (!cx || !cx.classList.contains("v")) abre(false); }
  }, 1000);
})();
