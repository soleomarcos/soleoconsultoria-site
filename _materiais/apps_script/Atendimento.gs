/**
 * Pré-atendimento (/pre-atendimento/): registra as respostas em planilha própria e avisa o atendimento@.
 * Arquivo do mesmo projeto do Codigo.gs, de onde usa limpa_, folga_, envia_, botao_, esc_, agora_, hoje_ e txtData_.
 * A planilha é criada no primeiro envio. Nenhuma resposta é obrigatória.
 */
var AT = { POR_DIA: 100, ABA: 'Respostas' };
/** nome do campo no site, título na planilha e no aviso, tamanho máximo */
var AT_CAMPOS = [
  ['nome', 'Nome', 80], ['contato', 'Contato', 120], ['agenda', 'Já escolheu horário', 20],
  ['assunto', 'Assuntos', 400], ['relato', 'O que está acontecendo', 3000], ['prazo', 'Prazo correndo', 40], ['prazo_data', 'Data e o que vence', 200], ['perguntas', 'O que quer sair sabendo', 1500],
  ['d_impostos', 'Impostos', 1500], ['d_contratos', 'Contratos', 1500], ['d_cobranca', 'Clientes que não pagam', 1500], ['d_dividas', 'Dívidas', 1500], ['d_funcionarios', 'Funcionários', 1500], ['d_socios', 'Sócios, holding e sucessão', 1500],
  ['d_reclamacao', 'Reclamação ou indenização', 1500], ['d_financas', 'Finanças e gestão', 1500], ['d_marca', 'Marca', 1500], ['d_dados', 'Proteção de dados', 1500], ['d_licitacoes', 'Licitações', 1500], ['d_outro', 'Outro assunto', 1500],
  ['atividade', 'O que a empresa faz', 500], ['cidade', 'Cidade e estado', 100], ['tempo', 'Tempo de empresa', 40], ['pessoas', 'Pessoas', 40], ['regime', 'Regime de imposto', 60], ['faturamento', 'Faturamento anual', 60], ['clientes', 'Vende para', 200],
  ['contador', 'Contador', 60], ['contratos', 'Contratos escritos', 60], ['longos', 'Contrato longo ou público', 60], ['documentos', 'Documentos que já tem', 300]
];
var AT_FIXAS = ['Código', 'Recebido em', 'Avisado em', 'Origem'];

function atAba_(criar) {
  var id = props_().getProperty('AT_SHEET_ID');
  if (id) return SpreadsheetApp.openById(id).getSheetByName(AT.ABA);
  if (!criar) return null;
  var ss = SpreadsheetApp.create('Pré-atendimento do site · Soléo'), sh = ss.getSheets()[0].setName(AT.ABA);
  var cab = AT_FIXAS.concat(AT_CAMPOS.map(function (c) { return c[1]; }));
  sh.getRange(1, 1, 1, cab.length).setValues([cab]).setFontWeight('bold');
  sh.setFrozenRows(1); sh.setFrozenColumns(1);
  props_().setProperty('AT_SHEET_ID', ss.getId());
  return sh;
}

function atendimento_(p) {
  if (p.website) return { ok: true, codigo: '0000' }; // campo-isca
  if (Number(p.t || 0) < 3000) return { ok: false, erro: 'rapido' };
  var vals = AT_CAMPOS.map(function (c) { return limpa_(p[c[0]], c[2]); });
  if (!vals.some(function (v, i) { return v && AT_CAMPOS[i][0] !== 'agenda'; })) return { ok: false, erro: 'vazio' };
  var lock = LockService.getScriptLock(), cod, sh, n;
  lock.waitLock(20000);
  try {
    sh = atAba_(true);
    var v = sh.getRange(1, 1, sh.getLastRow(), 2).getValues(), dia = hoje_(), usados = {}, doDia = 0;
    v.forEach(function (r) { usados[r[0]] = true; if (txtData_(r[1]).slice(0, 10) === dia) doDia++; });
    if (doDia >= AT.POR_DIA) return { ok: false, erro: 'limite' };
    do { cod = atCodigo_(); } while (usados[cod]);
    sh.appendRow([cod, agora_(), '', limpa_(p.origem, 40)].concat(vals));
    n = sh.getLastRow();
    SpreadsheetApp.flush();
    if (folga_() > 0) { try { atAvisar_(cod, vals); sh.getRange(n, 3).setValue(agora_()); } catch (err) { console.error(err); } } // sem cota, sai em atAvisarPendentes_()
  } finally { lock.releaseLock(); }
  return { ok: true, codigo: cod };
}

/** quatro letras, sem as que se confundem ao telefone nem vogais (não forma palavra) */
function atCodigo_() { var L = 'BCDFGHJKLMNPQRTVWXZ', s = ''; for (var i = 0; i < 4; i++) s += L.charAt(Math.floor(Math.random() * L.length)); return s; }

function atAvisar_(cod, vals) {
  var val = function (k) { for (var i = 0; i < AT_CAMPOS.length; i++) if (AT_CAMPOS[i][0] === k) return String(vals[i] || '').replace(/^'/, ''); };
  var ls = AT_CAMPOS.map(function (c) { return [c[1], val(c[0])]; }).filter(function (x) { return x[1]; });
  var pl = 'https://docs.google.com/spreadsheets/d/' + props_().getProperty('AT_SHEET_ID') + '/edit', urg = val('prazo') === 'Sim, até 15 dias';
  var o = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(val('contato')) ? { replyTo: val('contato') } : {};
  envia_(CFG.AVISAR, (urg ? 'PRAZO CORRENDO · ' : '') + 'Pré-atendimento ' + cod + ': ' + (val('nome') || 'sem nome') + (val('assunto') ? ' · ' + val('assunto').slice(0, 80) : ''),
    ls.map(function (x) { return x.join(': '); }).join('\n') + '\n\nPlanilha: ' + pl,
    '<p style="margin:0 0 14px"><b>Código ' + cod + '</b></p>' + ls.map(function (x) { return '<p style="margin:0 0 10px"><b>' + x[0] + ':</b> ' + esc_(x[1]) + '</p>'; }).join('') + botao_(pl, 'Abrir a planilha'), o);
}

/** chamada de hora em hora por entregarFila() */
function atAvisarPendentes_() {
  var sh = atAba_(false);
  if (!sh || sh.getLastRow() < 2) return;
  sh.getDataRange().getValues().forEach(function (r, i) {
    if (!i || r[2] || folga_() < 1) return;
    try { atAvisar_(r[0], r.slice(AT_FIXAS.length)); sh.getRange(i + 1, 3).setValue(agora_()); } catch (err) { console.error(err); }
  });
}

/** chamada por rotinaDiaria(): apaga respostas com mais de CFG.MESES_GUARDA meses */
function atApagarAntigos_() {
  var sh = atAba_(false);
  if (sh && sh.getLastRow() > 1) apagarAntigos_(sh, sh.getDataRange().getValues(), { criado_em: 1 });
}
