/**
 * Comentários do site soleoconsultoria.com.br — recebe, modera e entrega.
 * Projeto Apps Script da conta atendimento@soleoconsultoria.com.br.
 *
 * Implantação: Implantar > Nova implantação > App da Web
 *   Executar como: Eu (atendimento@) · Quem pode acessar: Qualquer pessoa
 * Depois, rodar configurar() uma vez (cria a planilha "Comentários do site").
 *
 * Moderação: todo comentário entra como "pendente" e só aparece depois de aprovado.
 * Aprovar ou recusar pelo link do e-mail de aviso, ou trocando a coluna status na planilha
 * (pendente / aprovado / recusado). A coluna resposta, se preenchida, aparece abaixo do
 * comentário como "Resposta da Soléo".
 */
var CFG = {
  AVISAR: 'atendimento@soleoconsultoria.com.br',
  NOME_REMETENTE: 'Soléo Consultoria Empresarial',
  SITE: 'https://www.soleoconsultoria.com.br',
  TZ: 'America/Sao_Paulo',
  MAX_TEXTO: 2000,
  CACHE_S: 120
};
var ABA = 'Comentarios';
var COLS = ['id', 'pagina', 'nome', 'email', 'texto', 'status', 'resposta', 'criado_em', 'moderado_em', 'chave', 'empresa'];

function props_() { return PropertiesService.getScriptProperties(); }
function agora_() { return Utilities.formatDate(new Date(), CFG.TZ, 'yyyy-MM-dd HH:mm:ss'); }
function data_(d) { return d instanceof Date ? Utilities.formatDate(d, CFG.TZ, 'yyyy-MM-dd') : String(d).slice(0, 10); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

function aba_() {
  var id = props_().getProperty('SHEET_ID');
  if (!id) throw new Error('Rode configurar() antes.');
  return SpreadsheetApp.openById(id).getSheetByName(ABA);
}

/** Rodar uma vez após a primeira implantação. */
function configurar() {
  var id = props_().getProperty('SHEET_ID');
  if (!id) {
    var ss = SpreadsheetApp.create('Comentários do site · Soléo');
    id = ss.getId();
    props_().setProperty('SHEET_ID', id);
    var sh = ss.getSheets()[0];
    sh.setName(ABA);
    sh.getRange(1, 1, 1, COLS.length).setValues([COLS]).setFontWeight('bold');
    sh.setFrozenRows(1);
    var regra = SpreadsheetApp.newDataValidation().requireValueInList(['pendente', 'aprovado', 'recusado'], true).build();
    sh.getRange('F2:F').setDataValidation(regra);
    sh.setColumnWidth(5, 420);
    try { DriveApp.getFileById(id).addEditor(CFG.AVISAR); } catch (e) {}
  }
  Logger.log('Planilha: https://docs.google.com/spreadsheets/d/' + id + '/edit');
  return id;
}

function pagina_(p) {
  p = String(p || '').trim().replace(/^https?:\/\/[^\/]+/, '').split('#')[0].split('?')[0];
  if (!/^\/[a-z0-9\-\/]{1,200}$/.test(p)) return '';
  if (p.slice(-1) !== '/') p += '/';
  return p;
}

function limpa_(s, n) {
  return String(s || '').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, n);
}

// ------------------------------------------------------------------ leitura
function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.a === 'moderar') return moderar_(p);
  var pg = pagina_(p.p);
  if (!pg) return json_({ ok: false, erro: 'pagina' });
  return json_({ ok: true, itens: lista_(pg) });
}

function lista_(pg) {
  var cache = CacheService.getScriptCache();
  var k = 'l:' + pg;
  var c = cache.get(k);
  if (c) return JSON.parse(c);
  var v = aba_().getDataRange().getValues();
  var out = [];
  for (var i = 1; i < v.length; i++) {
    var r = v[i];
    if (r[1] === pg && r[5] === 'aprovado') {
      out.push({ id: r[0], nome: r[2], texto: r[4], resposta: r[6] || '', data: data_(r[7]) });
    }
  }
  try { cache.put(k, JSON.stringify(out), CFG.CACHE_S); } catch (err) {}
  return out;
}

// ------------------------------------------------------------------ envio
function doPost(e) {
  var p = (e && e.parameter) || {};
  try { return json_(receber_(p)); } catch (err) { return json_({ ok: false, erro: 'interno' }); }
}

function receber_(p) {
  if (p.empresa) return { ok: true }; // campo-isca: robôs preenchem, pessoas não veem
  if (Number(p.t || 0) < 4000) return { ok: false, erro: 'rapido' };
  var pg = pagina_(p.p);
  var nome = limpa_(p.nome, 80);
  var email = limpa_(p.email, 120).toLowerCase();
  var texto = limpa_(p.texto, CFG.MAX_TEXTO);
  if (!pg) return { ok: false, erro: 'pagina' };
  if (nome.length < 2) return { ok: false, erro: 'nome' };
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return { ok: false, erro: 'email' };
  if (texto.length < 10) return { ok: false, erro: 'texto' };
  if (p.aceite !== 'sim') return { ok: false, erro: 'aceite' };
  if ((texto.match(/https?:\/\//g) || []).length > 2) return { ok: false, erro: 'links' };

  var cache = CacheService.getScriptCache();
  var rk = 'r:' + Utilities.base64EncodeWebSafe(email).slice(0, 200);
  var n = Number(cache.get(rk) || 0);
  if (n >= 5) return { ok: false, erro: 'limite' };
  cache.put(rk, String(n + 1), 3600);

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  var id, chave;
  try {
    id = 'c' + Utilities.getUuid().slice(0, 8);
    chave = 'k' + Utilities.getUuid().replace(/-/g, '');
    aba_().appendRow([id, pg, nome, email, texto, 'pendente', '', agora_(), '', chave, '']);
  } finally { lock.releaseLock(); }
  avisar_(id, chave, pg, nome, email, texto);
  return { ok: true, pendente: true };
}

function avisar_(id, chave, pg, nome, email, texto) {
  var url = ScriptApp.getService().getUrl();
  var ap = url + '?a=moderar&id=' + id + '&k=' + chave + '&s=aprovado';
  var rc = url + '?a=moderar&id=' + id + '&k=' + chave + '&s=recusado';
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); };
  var html = '<div style="font-family:Arial,sans-serif;font-size:15px;color:#1f2937;max-width:620px">'
    + '<p><b>Novo comentário em</b> <a href="' + CFG.SITE + pg + '">' + esc(pg) + '</a></p>'
    + '<p><b>' + esc(nome) + '</b> &lt;' + esc(email) + '&gt;</p>'
    + '<blockquote style="border-left:4px solid #c89f54;margin:0;padding:8px 14px;background:#fbf7ec;white-space:pre-wrap">' + esc(texto) + '</blockquote>'
    + '<p style="margin-top:20px"><a href="' + ap + '" style="background:#1a7a43;color:#fff;padding:10px 18px;text-decoration:none;border-radius:4px">Aprovar</a> &nbsp; '
    + '<a href="' + rc + '" style="background:#b3122d;color:#fff;padding:10px 18px;text-decoration:none;border-radius:4px">Recusar</a></p>'
    + '<p style="font-size:13px;color:#4b5563">Para responder publicamente, escreva na coluna "resposta" da planilha.</p></div>';
  MailApp.sendEmail({ to: CFG.AVISAR, subject: 'Comentário novo no site: ' + pg, htmlBody: html, name: CFG.NOME_REMETENTE, replyTo: email });
}

function moderar_(p) {
  var s = p.s === 'aprovado' ? 'aprovado' : (p.s === 'recusado' ? 'recusado' : '');
  var msg = 'Link inválido.';
  if (s && p.id && p.k) {
    var sh = aba_();
    var v = sh.getDataRange().getValues();
    for (var i = 1; i < v.length; i++) {
      if (String(v[i][0]) === p.id && String(v[i][9]) === p.k) {
        sh.getRange(i + 1, 6).setValue(s);
        sh.getRange(i + 1, 9).setValue(agora_());
        CacheService.getScriptCache().remove('l:' + v[i][1]);
        msg = 'Comentário ' + (s === 'aprovado' ? 'aprovado. Já aparece em ' : 'recusado em ') + v[i][1];
        break;
      }
    }
  }
  return HtmlService.createHtmlOutput('<p style="font-family:Arial,sans-serif;font-size:18px;padding:30px">' + msg + '</p>').setTitle('Comentários · Soléo');
}
