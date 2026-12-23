/* Formulário de contato em inglês e espanhol: monta a mensagem e abre o WhatsApp ou o e-mail do visitante. Nada é gravado no site. */
(function () {
  "use strict";
  var d = document, es = location.pathname.indexOf("/es/") === 0, dlg, tem = [];
  var T = es ? {
    h: "Cuéntenos qué necesita su empresa", p: "Respondemos en un máximo de 24 horas, en español, inglés o portugués.", x: "Cerrar", n: "Nombre", c: "Empresa", s: "País de la casa matriz", f: "Su correo electrónico",
    m: "Tema principal", ms: ["Reforma tributaria y precios", "Contratos", "Laboral", "Societario y entrada en Brasil", "Crédito y flujo de caja", "Reclamos y disputas", "Otro"], q: "Qué ocurre y qué necesita decidir", h2: "Fechas y horarios preferidos (con zona horaria)", hp: "Ej.: martes, 10:00, Madrid",
    w: "Enviar por WhatsApp", e: "Enviar por correo", er: "Indique su nombre y la empresa.", ef: "Revise el correo electrónico.", ok: "Su mensaje se abrió en otra ventana. Falta pulsar Enviar.", sel: "Temas de su agenda:", ola: "¡Hola, Soléo! Me gustaría agendar una reunión para mi empresa.", as: "Solicitud de reunión", pv: "El mensaje se abre en su aplicación, listo para enviar. Este sitio no guarda los datos."
  } : {
    h: "Tell us what your company needs", p: "We reply within 24 hours, in English, Spanish or Portuguese.", x: "Close", n: "Name", c: "Company", s: "Head office country", f: "Your email",
    m: "Main topic", ms: ["Tax reform and pricing", "Contracts", "Labor", "Corporate and market entry", "Credit and cash flow", "Claims and disputes", "Other"], q: "What is happening and what you need to decide", h2: "Preferred dates and times (with time zone)", hp: "E.g. Tuesday, 10 am, New York",
    w: "Send by WhatsApp", e: "Send by email", er: "Please enter your name and company.", ef: "Please check the email address.", ok: "Your message opened in another window. You still need to press Send.", sel: "Topics on your agenda:", ola: "Hello, Soléo! I would like to book a consultation for my company.", as: "Consultation request", pv: "The message opens in your own app, ready to send. This website does not store your details."
  };
  function cria() {
    dlg = d.createElement("dialog"); dlg.className = "in12"; dlg.setAttribute("aria-labelledby", "in12-t");
    dlg.innerHTML = '<form novalidate><button type="button" class="x12" aria-label="' + T.x + '">×</button><h2 id="in12-t">' + T.h + "</h2><p>" + T.p + '</p><div class="gr12">' +
      "<label>" + T.n + '<input name="n" autocomplete="name" required></label><label>' + T.c + '<input name="c" autocomplete="organization" required></label>' +
      "<label>" + T.f + '<input name="f" type="email" autocomplete="email"></label><label>' + T.s + '<input name="s" autocomplete="country-name"></label></div>' +
      '<div class="ag12"></div><label class="tm12">' + T.m + '<select name="m">' + T.ms.map(function (o) { return "<option>" + o + "</option>"; }).join("") + "</select></label><label>" + T.q + '<textarea name="q" rows="3"></textarea></label><label>' + T.h2 + '<input name="h" placeholder="' + T.hp + '"></label>' +
      '<div class="bt12"><button type="submit" value="w">' + T.w + '</button><button type="submit" class="em12" value="e">' + T.e + '</button></div><p class="ms12" role="status"></p><p class="pv12">' + T.pv + "</p></form>";
    d.body.appendChild(dlg);
    var f = dlg.querySelector("form"), ms = dlg.querySelector(".ms12");
    dlg.querySelector(".x12").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (k) { return f.elements[k].value.trim(); };
      ms.className = "ms12 er";
      if (!v("n") || !v("c")) { ms.textContent = T.er; f.elements[v("n") ? "c" : "n"].focus(); return; }
      if (!f.elements.f.validity.valid) { ms.textContent = T.ef; f.elements.f.focus(); return; }
      var L = [T.ola, "", T.n + ": " + v("n"), T.c + ": " + v("c")];
      if (v("f")) L.push("Email: " + v("f"));
      if (v("s")) L.push(T.s + ": " + v("s"));
      if (tem.length) L.push("", T.sel, tem.map(function (x) { return "• " + x; }).join("\n")); else L.push(T.m + ": " + v("m"));
      if (v("q")) L.push("", v("q"));
      if (v("h")) L.push("", T.h2 + ": " + v("h"));
      var por = e.submitter && e.submitter.value === "e" ? "email" : "whatsapp", tx = encodeURIComponent(L.join("\n"));
      if (por === "email") location.href = "mailto:atendimento@soleoconsultoria.com.br?subject=" + encodeURIComponent(T.as + ": " + v("c")) + "&body=" + tx;
      else window.open("https://wa.me/5543991560185?text=" + tx, "_blank", "noopener");
      ms.className = "ms12"; ms.textContent = T.ok;
      if (window.gtag) window.gtag("event", "generate_lead", { method: por, origem: "form_" + (es ? "es" : "en") });
    });
  }
  window.soleo12 = function (temas) {
    if (!dlg) cria();
    tem = temas || [];
    var ag = dlg.querySelector(".ag12"); ag.textContent = "";
    dlg.querySelector(".tm12").hidden = tem.length > 0;
    if (tem.length) {
      var p = d.createElement("label"), u = d.createElement("ul"); p.textContent = T.sel; p.style.marginBottom = "4px"; u.className = "tp12";
      tem.forEach(function (x) { var l = d.createElement("li"); l.textContent = x; u.appendChild(l); }); ag.append(p, u);
    }
    dlg.querySelector(".ms12").textContent = "";
    if (!dlg.open) dlg.showModal();
  };
  d.addEventListener("click", function (e) {
    var b = e.target.closest("[data-in12]"), m = d.querySelector(".mb12[open]");
    if (m && (!m.contains(e.target) || e.target.closest("a"))) m.open = false;
    if (b) window.soleo12([]);
  });
})();
