/* Materiais: filtro por perfil e pedido do arquivo. O envio vai para o Apps Script do atendimento@ (_materiais/apps_script). */
(function () {
  "use strict";
  var d = document, w = window, t0 = Date.now(), BOL = "https://script.google.com/macros/s/AKfycbzDZl4RAbxwoZYTDowiIbuvhYfi_hbofojuKNJVtQ1KF8DND2FNuq3EN9UuxnH04R5c/exec";
  function ev(n, p) { if (w.gtag) w.gtag("event", n, p || {}); }
  function el(t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }

  var bs = [].slice.call(d.querySelectorAll(".fl16 button")), ct = d.querySelector(".ct16");
  function filtra(f) {
    var n = 0;
    bs.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.f === f)); });
    [].forEach.call(d.querySelectorAll(".gr16"), function (g) {
      var k = 0;
      [].forEach.call(g.querySelectorAll("li[data-p]"), function (l) { l.hidden = !!f && l.dataset.p.split(" ").indexOf(f) < 0; if (!l.hidden) k++; });
      g.hidden = !k; n += k;
    });
    ct.textContent = f ? n + (n === 1 ? " material" : " materiais") + " para o seu perfil" : "";
  }
  bs.forEach(function (b) { b.addEventListener("click", function () { filtra(b.dataset.f); ev("filtro_material", { perfil: b.dataset.f || "todos" }); }); });

  var f = d.querySelector("form[data-mat]");
  if (!f) return;
  var s = f.querySelector(".ms16"), b = f.querySelector("button"), eq = f.querySelector(".eq16"), mat = f.dataset.mat, ini = false;
  var M = { nome: "Informe o seu nome.", email: "Informe um e-mail válido.", perfil: "Escolha o seu perfil.", aceite: "Marque a autorização para receber o material.", limite: "Você já fez vários pedidos hoje. Tente de novo amanhã ou fale conosco pelo WhatsApp.", rapido: "Aguarde alguns segundos e envie de novo." };
  var ER = "Não foi possível enviar agora. Tente de novo em alguns minutos ou fale conosco pelo WhatsApp.";
  function erro(x) { s.className = "ms16 er"; s.textContent = x; }
  f.addEventListener("focusin", function () { if (!ini) { ini = true; ev("form_start", { form_name: "material", material: mat }); } });
  f.perfil.addEventListener("change", function () { eq.hidden = !/^(dono|gerente)$/.test(f.perfil.value); if (eq.hidden) f.equipe.value = ""; });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var r = f.querySelector(":invalid");
    if (r) { erro(M[r.name] || "Confira os campos."); r.focus(); return; }
    if (!f.dataset.api) { erro(ER); return; }
    var p = new URLSearchParams(new FormData(f)), em = f.email.value, nm = f.nome.value, bol = f.boletim.checked;
    p.append("material", mat); p.append("pagina", location.pathname); p.append("origem", (/[?&]utm_source=([\w.-]{1,40})/.exec(location.search) || [0, ""])[1]); p.append("t", String(Date.now() - t0));
    b.disabled = true; s.className = "ms16"; s.textContent = "Enviando…";
    fetch(f.dataset.api, { method: "POST", body: p }).then(function (x) { return x.json(); }).then(function (j) {
      if (!j || !j.ok) { b.disabled = false; erro(M[j && j.erro] || ER); return; }
      ev("generate_lead", { method: "material", material: mat, perfil: f.perfil.value });
      if (bol) fetch(BOL, { method: "POST", mode: "no-cors", body: new URLSearchParams({ email: em, nome: nm, aceite: "sim", origem: "material-" + mat }) }).catch(function () {});
      var c = el("div", "ok16"); c.tabIndex = -1; c.setAttribute("role", "status");
      c.append(el("h3", "", "Pedido recebido"), el("p", "", (j.fila ? "O material vai para " + em + " em até um dia." : "Enviamos o material para " + em + ". Ele chega em alguns minutos.") + " Se não aparecer, veja a caixa de spam."));
      if (bol) c.append(el("p", "", "Para o boletim, confirme a inscrição no outro e-mail que enviamos."));
      var a = el("a", "", "Ver outros materiais"); a.href = "/materiais/"; c.append(a);
      f.replaceChildren(c); c.focus();
    }).catch(function () { b.disabled = false; erro(ER); });
  });
})();
