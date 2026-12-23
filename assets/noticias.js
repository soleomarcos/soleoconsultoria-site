/* Preenche <div data-noticias="lateral"> com as manchetes de /boletim/noticias.json. Sem notícia, o bloco não aparece. */
(function () {
  var alvos = document.querySelectorAll('[data-noticias="lateral"]');
  if (!alvos.length || !window.fetch) return;
  function el(tag, cls, txt) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (txt) n.textContent = txt;
    return n;
  }
  function link(url, txt, ev) {
    var a = el("a", "", txt);
    a.href = url;
    a.setAttribute("data-c11", ev);
    return a;
  }
  fetch("/boletim/noticias.json", { cache: "no-cache" }).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function (d) {
    /* na própria edição, as manchetes já estão na página */
    if (!d.itens || !d.itens.length || location.pathname === d.edicao) return;
    var dia = d.data.split("-");
    alvos.forEach(function (alvo) {
      var s = el("section", "ntl"), ul = el("ul"), p = el("p", "nt-l");
      s.setAttribute("aria-label", "Notícias do dia");
      s.appendChild(el("b", "", "Notícias do dia"));
      s.appendChild(el("p", "nt-d", dia[2] + "/" + dia[1] + "/" + dia[0]));
      d.itens.forEach(function (x) {
        var li = el("li"), a = link(x.url, "", "noticias");
        a.appendChild(el("span", "", x.selo));
        a.appendChild(document.createTextNode(x.titulo));
        li.appendChild(a);
        ul.appendChild(li);
      });
      s.appendChild(ul);
      p.appendChild(link(d.edicao, "Ler a edição completa", "noticias-edicao"));
      s.appendChild(p);
      alvo.replaceChildren(s);
    });
  }).catch(function () {});
})();
