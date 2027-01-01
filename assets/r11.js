/* Rodada 11: comportamento do menu lateral, WhatsApp, convite do boletim, filtros e busca. */
(function () {
  "use strict";
  var d = document, w = window, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var DIA = 864e5, P = location.pathname, lg = (/^\/(en|es|pt-pt)\//.exec(P) || [0, "pt"])[1];
  /* textos do convite do boletim, por idioma */
  var N = {
    pt: { x: "Fechar convite", h: "O que mudou hoje para a sua empresa", p: "Todos os dias, às 10h: economia, mercados e tribunais, com o efeito de cada notícia para a empresa. No sábado, o resumo da semana. No domingo, a agenda da semana que começa. É gratuito.", e: "E-mail", n: "Nome (opcional)", c: "Quero receber o boletim e li a", pp: "Política de Privacidade", b: "Receber o boletim", nao: "Agora não", ee: "Confira o e-mail.", ec: "Marque a autorização para receber o boletim.", en: "Enviando…", ok: "Quase lá. Enviamos um e-mail para você confirmar a inscrição. Se não chegar em alguns minutos, veja a caixa de spam.", f: "Fechar", er: "Não foi possível enviar agora. Tente de novo em alguns minutos." },
    "pt-pt": { x: "Fechar convite", h: "O que mudou hoje para as empresas no Brasil", p: "Todos os dias, às 10h de Brasília: economia, mercados e tribunais, com o efeito de cada notícia para a empresa. Ao sábado, o resumo da semana. Ao domingo, a agenda da semana que começa. É gratuito.", e: "E-mail", n: "Nome (opcional)", c: "Quero receber o boletim e li a", pp: "Política de Privacidade", b: "Receber o boletim", nao: "Agora não", ee: "Verifique o e-mail.", ec: "Assinale a autorização para receber o boletim.", en: "A enviar…", ok: "Quase pronto. Enviámos um e-mail para confirmar a inscrição. Se não chegar dentro de alguns minutos, veja a pasta de spam.", f: "Fechar", er: "Não foi possível enviar agora. Tente novamente dentro de alguns minutos." },
    en: { x: "Close invitation", h: "What changed today for companies in Brazil", p: "Every day, 10 am Brasília time: the economy, markets and court rulings, with what each story means for companies. It is free and written in Portuguese, a good fit for your team in Brazil.", e: "Email", n: "Name (optional)", c: "I want to receive the bulletin and have read the", pp: "Privacy Policy (in Portuguese)", b: "Get the bulletin", nao: "Not now", ee: "Please check the email address.", ec: "Please tick the box to receive the bulletin.", en: "Sending…", ok: "Almost done. We sent an email in Portuguese with a button to confirm your subscription. If it does not arrive in a few minutes, check your spam folder.", f: "Close", er: "We could not send it now. Please try again in a few minutes.", fl: "Prefer English? Tell us what you need" },
    es: { x: "Cerrar invitación", h: "Qué cambió hoy para las empresas en Brasil", p: "Todos los días, a las 10 h de Brasilia: economía, mercados y tribunales, con el efecto de cada noticia para la empresa. Es gratuito y está escrito en portugués, útil para su equipo en Brasil.", e: "Correo electrónico", n: "Nombre (opcional)", c: "Quiero recibir el boletín y leí la", pp: "Política de Privacidad (en portugués)", b: "Recibir el boletín", nao: "Ahora no", ee: "Revise el correo electrónico.", ec: "Marque la autorización para recibir el boletín.", en: "Enviando…", ok: "Casi listo. Le enviamos un correo en portugués con un botón para confirmar la suscripción. Si no llega en unos minutos, revise el correo no deseado.", f: "Cerrar", er: "No fue posible enviar ahora. Intente de nuevo en unos minutos.", fl: "¿Prefiere español? Cuéntenos qué necesita" }
  }[lg];
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function ev(n, p) { if (w.gtag) w.gtag("event", n, p || {}); }
  function norm(s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function digitando() { var a = d.activeElement; return a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) && a.type !== "checkbox"; }

  /* ---- WhatsApp: balão aparece uma vez e, fechado, some por 7 dias ---- */
  var bal = $(".bal11");
  if (bal) {
    /* só depois da primeira tela: antes disso o balão cobria os botões de contato do topo no celular */
    if (Date.now() - (+get("s11_bal") || 0) > 7 * DIA) setTimeout(function () {
      var mostra = function () { if (w.scrollY > innerHeight * .6) { bal.classList.add("v"); removeEventListener("scroll", mostra); } };
      addEventListener("scroll", mostra, { passive: true }); mostra();
    }, 3500);
    $("button", bal).addEventListener("click", function () { bal.classList.remove("v"); set("s11_bal", Date.now()); });
  }

  /* ---- contato: a mensagem pronta diz de que página a pessoa veio; clique na agenda é medido ---- */
  var pag = bal && (/\(página "(.+?)"\)/.exec(decodeURIComponent($("a", bal).href)) || [])[1], GER = "Gostaria de agendar um atendimento para a minha empresa.";
  if (lg === "pt" && pag) $$('a[href*="wa.me/"]').forEach(function (a) {
    if (decodeURIComponent(a.href).slice(-GER.length) === GER) a.href += encodeURIComponent(' (página "' + pag + '")');
  });
  /* pergunta do tema (.ctam): vale também para a barra lateral, o convite automático e as mensagens genéricas */
  var tm = lg === "pt" && $("main .ctam"), tmQ = "", tmT = "", tmH = "";
  if (tm) {
    var tx = $("p", tm).textContent, q = tx.indexOf("?") + 1; tmH = $("a", tm).href;
    if (q > 0) { tmQ = tx.slice(0, q).trim(); tmT = tx.slice(q).trim(); }
    if (tmQ && $(".ct15 b")) { $(".ct15 b").textContent = tmQ; if (tmT) $(".ct15 p").textContent = tmT; }
    $$('a[href*="wa.me/"]').forEach(function (a) { if (a.closest(".ct15") || decodeURIComponent(a.href).indexOf(GER) > -1) a.href = tmH; });
  }
  d.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]"); if (!a) return;
    if (a.href.indexOf("wa.me/55") > -1) set("s11_ct", "ok");
    if (a.dataset.ev === "wa_meio") ev("contato_meio", { page_path: P });
    if (a.href.indexOf("calendar.app.google") > -1) ev("agenda_click", { page_path: P });
    /* medição única das chamadas: method = tipo, section = lugar na página */
    var h = a.href, tp = /wa\.me\/|\/pre-atendimento\//.test(h) ? "contato" : /calendar\.app\.google/.test(h) ? "agenda" : /simulador|calculadora|diagnostico|monte-seu-pacote/.test(h) ? "simulador" : /\/(materiais|baixar)\//.test(h) ? "material" : "";
    if (tp && h.split("#")[0] !== location.href.split("#")[0]) ev("chamada", { method: tp, section: lugar(a), link_text: a.textContent.trim().slice(0, 40), page_path: P });
  });
  function lugar(a) {
    var r = { ".caso": "caso", ".vend": "topico", ".rs11": "resultado", ".ctam": "meio", ".fim17": "fim", ".lat11": "lateral", "header": "topo", "main": "texto" }, k;
    for (k in r) if (a.closest(k)) return r[k];
    return "fixo";
  }
  $$(".caso details").forEach(function (x) {
    x.addEventListener("toggle", function () { if (x.open) ev("chamada", { method: "caso", section: "caso", link_text: $("summary", x).textContent.slice(0, 40), page_path: P }); });
  });

  /* ---- calculadoras: botão ao lado do resultado, com o valor calculado na mensagem ---- */
  var RS = lg === "en" ? { q: "Would you like to check this result with people who handle both the numbers and the contract? Send us the figures and we tell you what to adjust. The first meeting has no cost.", b: "Contact us", o: "Hello! I used the CBS and IBS simulator. ", v: "Sales of ", c: " and purchases of ", m: " in the month. ", f: " I would like to check the result with you.", s: "en-US" }
    : lg === "es" ? { q: "¿Quiere revisar este resultado con quien hace la cuenta y el contrato? Envíenos los valores y le decimos qué ajustar. La primera reunión no tiene costo.", b: "Contáctenos", o: "¡Hola! Usé el simulador de CBS e IBS. ", v: "Ventas de ", c: " y compras de ", m: " en el mes. ", f: " Quiero revisar el resultado con ustedes.", s: "es" }
    : { q: "Quer conferir este resultado com quem faz a conta e o contrato? Envie os valores e dizemos o que ajustar. A primeira reunião não tem custo.", b: "Fale conosco", v: "Vendas de ", c: " e compras de ", m: " no mês. ", f: " Quero conferir o resultado com vocês.", s: "pt-BR" };
  if (lg !== "pt-pt") [["form.sim #out", "o simulador de CBS e IBS"], ['form[data-calc="clt"] .r', "a calculadora de custo de um funcionário"], ['form[data-calc="cet"] .r', "a calculadora de custo do crédito"], ['form[data-calc="das"] .r', "a calculadora do Simples"]].forEach(function (x) {
    var o = $(x[0]); if (!o) return;
    var b = d.createElement("div"); b.className = "ctam rs11"; b.hidden = true;
    b.innerHTML = '<p>' + RS.q + '</p><a target="_blank" rel="noopener">' + RS.b + '</a>';
    o.after(b);
    var f = o.closest("form"), monta = function () {
      var l = $("tr.hl", o), v = $(".v", o), c = l && $$("td", l), t = "", R = function (n) { return "R$ " + (+n || 0).toLocaleString(RS.s); };
      if (c && x[0].indexOf("#out") > -1) t = +$("#rev").value > 0 ? RS.v + R($("#rev").value) + RS.c + R($("#pur").value) + RS.m + c[0].textContent + ": " + c[1].textContent + "." : "";
      else if (c && x[0].indexOf("clt") > -1) t = "Salário de " + R(f.elements.sal.value) + ". Custo médio por mês: " + c[1].textContent + ".";
      else if (c && v) t = v.textContent.split(". ")[0].replace(/\.$/, "") + ".";
      b.hidden = !t;
      if (t) $("a", b).href = "https://wa.me/5543991560185?text=" + encodeURIComponent((RS.o || "Olá! Usei " + x[1] + " do site. ") + t.replace(/\u00a0/g, " ") + RS.f);
    };
    new MutationObserver(monta).observe(o, { childList: true }); monta();
  });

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
      var fx = $(".au15") || $("nav.ixf"), lim = (fx ? fx.getBoundingClientRect().bottom : 90) + 40;
      alvos.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < lim) c = i; });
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

  /* ---- listas longas: 6 itens e o botão "Mostrar mais" ---- */
  var velhos = { reforma: "reforma-tributaria-2027", contratos: "contratos", gestao: "caixa-credito-e-dividas", imoveis: "imoveis" };
  if (location.pathname === "/artigos/" && velhos[location.hash.slice(1)]) location.replace("/temas/" + velhos[location.hash.slice(1)] + "/");
  $$("main.idx .cards").forEach(function (c) { c.dataset.mais = 6; }); /* a lista de /artigos/ é marcada aqui: os geradores inserem artigo pelo texto exato da abertura dela */
  $$("[data-mais]").forEach(function (cx) {
    var ini = +cx.dataset.mais, lim = ini, its = [].slice.call(cx.children), nome = cx.dataset.nome || "artigos";
    var capa = $$(".cp14 a").map(function (a) { return a.pathname; }), busca = false;
    var pe = d.createElement("div"), st = d.createElement("p"), bt = d.createElement("button");
    pe.className = ini < 6 ? "mm11 cur" : "mm11"; bt.type = "button"; bt.textContent = "Mostrar mais"; st.setAttribute("role", "status"); pe.append(bt, st); cx.after(pe); cx.classList.add("pr11");
    var ap = function () {
      var n = 0, v = 0;
      its.forEach(function (i, x) {
        var ok = !i._fora && (busca || capa.indexOf(i.pathname) < 0); /* o que já está nos destaques não se repete */
        if (ok) n++; i.hidden = !ok || n > lim; if (!i.hidden) v++;
      });
      bt.hidden = v >= n; pe.hidden = n <= ini; st.textContent = "Mostrando " + v + " de " + n + " " + nome;
    };
    bt.addEventListener("click", function () {
      var at = its.filter(function (i) { return !i.hidden; }).length; lim += 12; ap();
      var p = its.filter(function (i) { return !i.hidden; })[at]; if (p) p.focus({ preventScroll: true });
      ev("mostrar_mais", { visiveis: Math.min(lim, its.length) });
    });
    cx.filtra = function (b, tudo) { busca = b; lim = tudo ? 1e9 : ini; ap(); };
    ap();
  });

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
        i._fora = !ok; if (ok) n++;
      });
      if (cx.filtra) cx.filtra(!!q.length); /* lista única: segue com 6 e o botão */
      $$("[data-mais]", cx).forEach(function (l) { l.filtra(!!q.length, !!f || q.length > 0); }); /* várias listas: o filtro mostra tudo o que casa */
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
  var URLN = "https://script.google.com/macros/s/AKfycbzDZl4RAbxwoZYTDowiIbuvhYfi_hbofojuKNJVtQ1KF8DND2FNuq3EN9UuxnH04R5c/exec", cx = null, antes = null;
  /* envio usado pelo convite e pelo campo de e-mail do topo das barras laterais */
  function envia(f, m, b, origem, depois) {
    var cls = m.className;
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (f.website.value) return;
      m.className = cls + " er";
      if (!f.email.validity.valid || !f.email.value) { m.textContent = N.ee; f.email.focus(); return; }
      if (!f.aceite.checked) { m.textContent = N.ec; f.aceite.focus(); return; }
      var tx = b.textContent; b.disabled = true; b.textContent = N.en; m.textContent = "";
      fetch(URLN, { method: "POST", mode: "no-cors", body: new URLSearchParams(new FormData(f)) }).then(function () {
        set("s11_nl", "ok"); ev("generate_lead", { method: "newsletter", origem: origem });
        f.innerHTML = '<p class="' + cls + ' ok" role="status" tabindex="-1">' + N.ok + "</p>"; f.firstChild.focus();
        if (depois) depois();
      }).catch(function () { b.disabled = false; b.textContent = tx; m.className = cls + " er"; m.textContent = N.er; });
    });
  }
  $$("form[data-nl15]").forEach(function (f) { envia(f, $(".ms15", f), $("button", f), f.origem.value); });
  function cria() {
    cx = d.createElement("div"); cx.className = "nl11"; cx.setAttribute("role", "dialog"); cx.setAttribute("aria-labelledby", "nl11-t");
    cx.innerHTML = '<button type="button" class="x11" aria-label="' + N.x + '">×</button><h2 id="nl11-t">' + N.h + '</h2><p>' + N.p + '</p>' +
      '<form novalidate><label>' + N.e + '<input type="email" name="email" required autocomplete="email"></label><label>' + N.n + '<input type="text" name="nome" autocomplete="name"></label><input class="hp11" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="origem" value="popup' + (lg === "pt" ? "" : "-" + lg) + '">' +
      '<label class="ck11"><input type="checkbox" name="aceite" value="sim" required><span>' + N.c + ' <a href="/politica-de-privacidade/">' + N.pp + '</a>.</span></label><button type="submit" class="ev11">' + N.b + '</button><p class="ms11" role="status"></p></form>' + (N.fl ? '<button type="button" class="nao11 fl11" data-in12>' + N.fl + "</button>" : "") + '<button type="button" class="nao11 nn11">' + N.nao + '</button>';
    d.body.appendChild(cx);
    var f = $("form", cx), m = $(".ms11", cx), bs = $('form[data-nl15] [name="origem"][value^="barra-setor-"]');
    if (bs) { f.origem.value = bs.value.replace("barra", "popup"); $("p", cx).textContent = $("p", bs.form).textContent + " É gratuito."; }
    $(".x11", cx).addEventListener("click", fecha); $$(".nao11", cx).forEach(function (b) { b.addEventListener("click", function () { fecha(); if (b.hasAttribute("data-in12") && !w.soleo12) location.hash = "contact"; }); });
    envia(f, m, $(".ev11", cx), "popup", function () { $(".nn11", cx).textContent = N.f; });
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

  /* ---- convite de contato: um só, quando o texto termina ----
     Artigos, setores, serviços, áreas e problemas, em português. Quatro saídas (WhatsApp, agenda, material do tema, boletim
     por e-mail), cada uma medida em convite_fim (method = saída). Aparece quando as perguntas frequentes (ou a caixa de contato final) entram na tela.
     Fechou: 7 dias sem repetir. Já chamou no WhatsApp ou na agenda: nunca mais. */
  var fim = lg === "pt" && pag && /^\/(artigos\/.|reforma-tributaria-por-setor\/|servicos\/|areas-de-atuacao\/|problemas-da-empresa\/|para-contadores\/)/.test(P) && ($("main .faq") || $("main .cta6") || $("main").lastElementChild), cf = null;
  /* material pelo assunto do endereço; link para um material dentro do texto tem preferência */
  var MAT = [
    [/5x2|6x1|escala|domingo|feriado|hora-extra|jornada/, "planilha-escala-5x2", "Planilha de escala"],
    [/advertencia|justa-causa|atestado|demiti|demiss|assedio/, "modelo-advertencia-e-suspensao", "Modelos de advertência"],
    [/cobra|devedor|inadimpl|calote|protesto|cheque/, "roteiro-de-cobranca", "Roteiro de cobrança"],
    [/trabalho-hibrido|avaliacao-de|pratica-de-gestao/, "avaliacao-de-desempenho", "Ficha de avaliação"],
    [/contrat|franquia|distrato|clausula|aluguel|locacao|fianca|parceria|acordo-de-socios|saida-de-socio/, "modelos-de-contrato-comentados", "Modelos de contrato"],
    [/por-setor|simples|\/mei-|cbs|reforma-trib|tributa|lucro-presumido|split/, "simples-dentro-ou-fora-do-das", "Guia do Simples 2027"],
    [/./, "planilha-fluxo-de-caixa-13-semanas", "Planilha de caixa"]
  ];
  function abreFim() {
    var l = $('a[href*="/materiais/"]:not([href$="/materiais/"])', $("main"));
    var m = MAT.filter(function (x) { return l ? l.href.indexOf(x[1]) > -1 : x[0].test(P); })[0] || [0, "", "Material para baixar"];
    var setor = /^\/reforma-tributaria-por-setor\/.+/.test(P);
    cf = d.createElement("div"); cf.className = "nl11 fim17"; cf.setAttribute("role", "dialog"); cf.setAttribute("aria-labelledby", "fim17-t");
    cf.innerHTML = '<button type="button" class="x11" aria-label="Fechar convite">×</button><h2 id="fim17-t">' + (tmQ || (setor ? "Quer fazer esta conta com os números da sua empresa?" : "Quer analisar este assunto no caso da sua empresa?")) + '</h2><p>A triagem e a primeira reunião não têm custo.</p>' +
      '<a class="ev11" data-m="whatsapp" target="_blank" rel="noopener">Fale conosco no WhatsApp</a><div class="op17"><a data-m="agenda" href="https://calendar.app.google/mGPh5BEN2R7zxZkr6" target="_blank" rel="noopener">Agendar reunião</a><a data-m="material">' + m[2] + '</a><button type="button" data-m="email"><span>Boletim por <span style="white-space:nowrap">e-mail</span></span></button></div>';
    $("[data-m=whatsapp]", cf).href = tmH || $("a", bal).href;
    $("[data-m=material]", cf).href = l ? l.href : "/materiais/" + (m[1] ? m[1] + "/" : "");
    var mede = function (x) { ev("convite_fim", { method: x, page_path: P }); };
    var sai = function (ok) { cf.classList.remove("v"); if (ok) set("s11_ct", "ok"); else if (get("s11_ct") !== "ok") set("s11_ct", Date.now()); };
    $$("[data-m]", cf).forEach(function (b) { b.addEventListener("click", function () { var x = b.dataset.m; mede(x); sai(x === "whatsapp" || x === "agenda"); if (x === "email") abre(true); }); });
    var x = function () { mede("fechou"); sai(); };
    $(".x11", cf).addEventListener("click", x);
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && cf.classList.contains("v")) x(); });
    d.body.appendChild(cf); requestAnimationFrame(function () { cf.classList.add("v"); });
    mede("exibido");
  }

  var st = get(fim ? "s11_ct" : "s11_nl");
  if (st === "ok" || Date.now() - (+st || 0) < (fim ? 7 : 30) * DIA || !$("main") || /^\/(boletim\/|politica-de-privacidade\/|mapa-do-site\/|404)$/.test(P) || $("form.nl-form")) return;
  var n = 0; try { n = (+sessionStorage.getItem("s11_n") || 0) + 1; sessionStorage.setItem("s11_n", n); } catch (e) {}
  var seg = 0, rel = setInterval(function () {
    if (d.hidden) return;
    seg++;
    var h = d.documentElement; prof = Math.max(prof, (h.scrollTop + innerHeight * .5) / h.scrollHeight);
    if ((fim ? seg >= 15 && fim.getBoundingClientRect().top < innerHeight * .6 : (seg >= 40 && prof > .45) || (n >= 3 && seg >= 20 && prof > .3)) && !digitando() && !$(".hd8.open") && !$(".tray.show") && !$("dialog[open]")) {
      clearInterval(rel);
      if (cx && cx.classList.contains("v")) return;
      /* um convite automático por visita, seja qual for */
      try { if (sessionStorage.getItem("s11_pop")) return; sessionStorage.setItem("s11_pop", "1"); } catch (e) {}
      if (fim) abreFim(); else abre(false);
    }
  }, 1000);
})();
