/* Painel do dia: setor lembrado, prazos com contagem, conteúdo que muda a cada dia e página inicial do navegador. HTML em _ferramentas/painel.py. */
(function () {
  "use strict";
  var d = document, $ = function (s, e) { return (e || d).querySelector(s); }, $$ = function (s, e) { return [].slice.call((e || d).querySelectorAll(s)); };
  function ev(n, p) { if (window.gtag) window.gtag("event", n, p); }
  function le(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function grava(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  /* cumprimento pela hora e data do aparelho */
  var h = new Date(), hr = h.getHours(), ola = $("#ola16");
  if (ola) ola.textContent = (hr >= 5 && hr < 12 ? "Bom dia" : hr >= 12 && hr < 18 ? "Boa tarde" : "Boa noite") + ". Hoje é " + h.toLocaleDateString("pt-BR", { weekday: "long", day: "numeric", month: "long" }) + ".";
  var dia = Math.floor(Date.UTC(h.getFullYear(), h.getMonth(), h.getDate()) / 864e5);
  function json(s) { var e = $(s); return e ? JSON.parse(e.textContent) : null; }

  /* setor */
  var bs = $$(".st16 button");
  function setor(s, clique) {
    var b = bs.filter(function (x) { return x.dataset.s === s; })[0];
    if (!b) return;
    bs.forEach(function (x) { var on = x === b; x.setAttribute("aria-pressed", on); $("#p16-" + x.dataset.s).hidden = !on; });
    if (clique) { grava("setor", s); ev("setor_escolha", { setor: s }); }
    else { var c = b.parentNode; c.scrollLeft = b.offsetLeft - (c.clientWidth - b.offsetWidth) / 2; }
  }
  bs.forEach(function (b) { b.addEventListener("click", function () { setor(b.dataset.s, true); }); });
  if (le("setor")) setor(le("setor"));
  $$("[data-ct16]").forEach(function (a) { a.addEventListener("click", function () { ev("contato_setor", { setor: a.dataset.ct16 }); }); });

  /* linhas dos índices com o dado do dia, que assets/indices.js já buscou */
  d.addEventListener("indices", function (e) {
    $$("svg[data-tr]").forEach(function (g) {
      var x = e.detail[g.getAttribute("data-tr")], v = x && x.serie.map(function (p) { return p[1]; });
      if (!v || v.length < 3) return;
      var a = Math.min.apply(0, v), b = Math.max.apply(0, v), p = v.map(function (y, i) { return [(i / (v.length - 1) * 88 + 2).toFixed(1), (30 - (y - a) / ((b - a) || 1) * 26).toFixed(1)]; }), u = p[p.length - 1];
      $("polyline", g).setAttribute("points", p.join(" "));
      $("circle", g).setAttribute("cx", u[0]); $("circle", g).setAttribute("cy", u[1]);
    });
  });

  /* prazos: some o que passou e mostra os quatro seguintes */
  var hoje = new Date(h.getFullYear(), h.getMonth(), h.getDate()), n = 0;
  $$(".ag16 li").forEach(function (l) {
    var p = l.dataset.d.split("-"), q = Math.round((new Date(+p[0], p[1] - 1, +p[2]) - hoje) / 864e5);
    l.hidden = q < 0 || n >= 4;
    if (!l.hidden) { n++; $("em", l).textContent = q === 0 ? "É hoje" : q === 1 ? "É amanhã" : "Faltam " + q + " dias"; }
  });

  /* dúvidas e leituras do dia */
  var R = json("#r16"), L = json("#l16");

  if (R) $$(".rs16 a").forEach(function (a, i) { var x = R[i][(dia + i) % R[i].length]; a.href = x[1]; $("b", a).textContent = x[0]; });
  if (L) {
    var cr = [];
    $$(".hs16 a").forEach(function (a, i) {
      var x = L[(dia * 3 + i) % L.length], g = $("img", a);
      a.href = x[2]; $("span", a).textContent = x[1];
      if (g.getAttribute("src") !== x[0]) g.src = x[0];
      if (x[3]) cr.push(x[3]);
    });
    $(".cr16 span").textContent = cr.join(" ");
  }

  /* pergunta do dia */
  var Q = json("#q16");
  if (Q) {
    var cx = $(".qz16"), op = $(".op16"), rp = $(".rp16"), im = $("img", cx);
    var k = dia % Q.length;
    var responde = function (o) {
      var p = Q[k];
      $$("button", op).forEach(function (b, i) { b.disabled = true; if (i === p.c) b.className = "ok"; else if (i === o) b.className = "no"; });
      rp.innerHTML = "<p><b></b> <span></span></p><a>Ver o passo a passo e a base legal</a><button type=\"button\">Outra pergunta</button>";
      $("b", rp).textContent = o === p.c ? "Você acertou." : "A resposta é “" + p.o[p.c] + "”.";
      $("span", rp).textContent = p.r;
      $("a", rp).href = p.u;
      $("button", rp).addEventListener("click", function () { k = (k + 1) % Q.length; mostra(); $("button", op).focus({ preventScroll: true }); });
      ev("pergunta_dia", { pergunta: p.u.split("#")[1], acertou: o === p.c ? "sim" : "nao" });
    };
    var mostra = function () {
      var p = Q[k];
      im.srcset = "/img/menu/" + p.f + "-m.webp 184w, /img/menu/" + p.f + ".webp 640w"; im.src = "/img/menu/" + p.f + ".webp";
      $("small", cx).textContent = p.a; $("h3", cx).textContent = p.q;
      op.innerHTML = "";
      p.o.forEach(function (t, i) { var b = d.createElement("button"); b.type = "button"; b.textContent = t; b.addEventListener("click", function () { responde(i); }); op.appendChild(b); });
      rp.innerHTML = "<p>Escolha uma resposta para ver a explicação.</p>";
    };
    mostra();
  }

  /* visita que veio da página inicial do navegador ou do ícone na tela: o endereço das instruções traz ?inicio=1. Conta uma por dia */
  var INI = "www.soleoconsultoria.com.br/?inicio=1", icone = navigator.standalone === true || (window.matchMedia && matchMedia("(display-mode: standalone)").matches);
  if ((icone || /[?&]inicio=1(&|$)/.test(location.search)) && le("inicio") !== String(dia)) {
    ev("visita_pagina_inicial", { origem: icone ? "icone" : "navegador", primeira: le("inicio") ? "nao" : "sim" });
    grava("inicio", String(dia));
  }

  /* como usar o site como página inicial */
  var bt = $("#ini16");
  if (bt && window.HTMLDialogElement) {
    var P = {
      Computador: ["No Chrome, abra o menu de três pontos e entre em Configurações.", "Clique em Inicialização.", "Escolha abrir uma página específica.", "Cole o endereço abaixo."],
      Android: ["No Chrome, abra o menu de três pontos e entre em Configurações.", "Toque em Página inicial e ative a opção.", "Escolha o endereço personalizado.", "Cole o endereço abaixo."],
      iPhone: ["Abra o site no Safari e toque em Compartilhar.", "Escolha Adicionar à Tela de Início.", "Toque em Adicionar. O brasão passa a ficar na tela, como um aplicativo."]
    }, dl;
    var passo = function (a) {
      $$(".ab16 button", dl).forEach(function (b) { b.setAttribute("aria-pressed", b.textContent === a); });
      $(".en16", dl).hidden = a === "iPhone";
      $("ol", dl).innerHTML = P[a].map(function (x) { return "<li>" + x + "</li>"; }).join("");
    };
    var copia = function (b) {
      var ok = function () { b.textContent = "Copiado"; ev("pagina_inicial_copiou", { aparelho: apar }); };
      var sel = function () { var r = d.createRange(); r.selectNodeContents($("code", dl)); var s = getSelection(); s.removeAllRanges(); s.addRange(r); };
      if (navigator.clipboard) navigator.clipboard.writeText("https://" + INI).then(ok, sel); else sel();
    }, apar = /iPhone|iPad/.test(navigator.userAgent) ? "iPhone" : /Android/.test(navigator.userAgent) ? "Android" : "Computador";
    bt.addEventListener("click", function () {
      if (!dl) {
        dl = d.createElement("dialog"); dl.className = "in16"; dl.setAttribute("aria-labelledby", "in16-t");
        dl.innerHTML = '<h2 id="in16-t">Abra o navegador já nesta página</h2><p>Leva menos de um minuto. O caminho depende do aparelho.</p><div class="ab16">' + Object.keys(P).map(function (x) { return '<button type="button">' + x + "</button>"; }).join("") + '</div><ol></ol><p class="en16"><code>' + INI + '</code><button type="button" class="cp16">Copiar</button></p><button type="button" class="fx16">Fechar</button>';
        d.body.appendChild(dl);
        dl.addEventListener("click", function (e) { if (e.target === dl || e.target.className === "fx16") dl.close(); else if (e.target.className === "cp16") copia(e.target); else if (P[e.target.textContent]) passo(e.target.textContent); });
        passo(apar);
        if (apar === "iPhone") history.replaceState(null, "", "/?inicio=1"); /* o Safari guarda no ícone o endereço aberto */
      }
      dl.showModal(); ev("pagina_inicial", { passo: "abriu", aparelho: apar });
    });
  } else if (bt) bt.hidden = true;
})();
