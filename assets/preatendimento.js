/* Pré-atendimento: abre a pergunta de cada assunto, guarda o rascunho na aba e envia ao Apps Script do atendimento@ (Atendimento.gs). */
(function () {
  "use strict";
  var d = document, w = window, f = d.getElementById("formulario"), t0 = Date.now(), K = "preatendimento", ini = false;
  if (!f) return;
  var s = f.querySelector(".ms17"), bs = [].slice.call(f.querySelectorAll("button"));
  var AGENDA = "https://calendar.app.google/mGPh5BEN2R7zxZkr6", WA = "https://wa.me/5543991560185?text=";
  var ER = "Não foi possível enviar agora. As suas respostas continuam aqui: tente de novo em alguns minutos ou fale conosco pelo WhatsApp.";
  var M = { vazio: "Responda a pelo menos uma pergunta para enviar.", rapido: "Aguarde alguns segundos e envie de novo.", limite: "Recebemos muitos envios hoje. Fale conosco pelo WhatsApp." };
  function ev(n, p) { if (w.gtag) w.gtag("event", n, p || {}); }
  function el(t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }
  function erro(x) { s.className = "ms17 er"; s.textContent = x; s.scrollIntoView({ block: "center" }); }

  /** a pergunta escondida não vai no envio */
  function mostra(id, on) { var b = d.getElementById("ab17-" + id); b.hidden = !on; [].forEach.call(b.querySelectorAll("input,textarea"), function (c) { c.disabled = !on; }); }
  function abre() {
    [].forEach.call(f.querySelectorAll("[data-abre]"), function (c) { mostra(c.dataset.abre, c.checked); });
    var p = f.querySelector("[name=prazo]:checked");
    mostra("prazo", !!p && p.value.indexOf("Sim") === 0);
  }
  function dados() {
    var o = {};
    new FormData(f).forEach(function (v, k) { v = String(v).trim(); if (v && k !== "website") o[k] = o[k] ? o[k] + "; " + v : v; });
    return o;
  }
  function guarda() { try { sessionStorage.setItem(K, JSON.stringify([].map.call(f.elements, function (c) { return /radio|checkbox/.test(c.type) ? c.checked : c.value; }))); } catch (e) {} }
  try {
    var g = JSON.parse(sessionStorage.getItem(K) || "[]");
    if (g.length === f.elements.length) [].forEach.call(f.elements, function (c, i) { if (/radio|checkbox/.test(c.type)) c.checked = g[i]; else if (/text/.test(c.type)) c.value = g[i]; });
  } catch (e) {}
  // temas escolhidos na página inicial (?pauta=a|b) entram no relato, se ele estiver vazio
  var pauta = new URLSearchParams(location.search).get("pauta");
  if (pauta && !f.relato.value) f.relato.value = "Quero falar sobre:\n" + pauta.slice(0, 1500).split("|").map(function (x) { return "• " + x; }).join("\n") + "\n";
  abre();
  // segundo toque desmarca: nenhuma resposta fica presa
  f.addEventListener("click", function (e) {
    var c = e.target;
    if (c.type !== "radio") return;
    if (c.dataset.on) { c.checked = false; delete c.dataset.on; abre(); guarda(); return; }
    [].forEach.call(f.elements[c.name], function (x) { delete x.dataset.on; });
    c.dataset.on = "1";
  });
  [].forEach.call(f.querySelectorAll("input[type=radio]:checked"), function (c) { c.dataset.on = "1"; });
  f.addEventListener("input", function () { if (!ini) { ini = true; ev("form_start", { form_name: "pre_atendimento" }); } abre(); guarda(); });

  function pronto(cod, o) {
    try { sessionStorage.removeItem(K); } catch (e) {}
    ev("generate_lead", { method: "pre_atendimento" });
    var c = el("div", "bl en17 ok17"); c.tabIndex = -1; c.setAttribute("role", "status");
    c.append(el("h2", "", "Recebemos as suas respostas"), el("p", "", o.nome ? "Vamos ler o caso antes da conversa. Guarde o código, se quiser citar estas respostas depois:" : "Vamos ler o caso antes da conversa. Informe este código na reunião, para encontrarmos as suas respostas:"), el("div", "cd17", cod));
    if (o.agenda !== "Sim") c.append(el("p", "", "Falta escolher o horário. No campo da dúvida, escreva o código."));
    var ac = el("div", "ac17"), a = el("a", "btn", "Escolher um horário"), z = el("a", "btn8 ol", "Enviar o código pelo WhatsApp");
    a.href = AGENDA; z.href = WA + encodeURIComponent("Olá! Respondi ao formulário de pré-atendimento. Código: " + cod);
    a.target = z.target = "_blank"; a.rel = z.rel = "noopener";
    if (o.agenda !== "Sim") ac.append(a);
    ac.append(z); c.append(ac); f.replaceChildren(c); c.focus({ preventScroll: true }); f.scrollIntoView();
  }
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var o = dados(), n = Object.keys(o).length;
    if (!n || (n === 1 && o.agenda)) { erro(M.vazio); return; }
    var p = new URLSearchParams(o);
    p.append("tipo", "atendimento"); p.append("website", f.website.value); p.append("t", String(Date.now() - t0));
    p.append("origem", (/[?&]utm_source=([\w.-]{1,40})/.exec(location.search) || [0, ""])[1]);
    bs.forEach(function (b) { b.disabled = true; }); s.className = "ms17"; s.textContent = "Enviando…";
    function volta(x) { bs.forEach(function (b) { b.disabled = false; }); erro(x); }
    fetch(f.dataset.api, { method: "POST", body: p }).then(function (x) { return x.json(); }).then(function (j) {
      if (j && j.ok && j.codigo) pronto(j.codigo, o); else volta(M[j && j.erro] || ER);
    }).catch(function () { volta(ER); });
  });
})();
