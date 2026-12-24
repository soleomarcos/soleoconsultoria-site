/**
 * Materiais do site soleoconsultoria.com.br: recebe o pedido, envia o arquivo por e-mail e registra na planilha.
 * Projeto Apps Script da conta atendimento@soleoconsultoria.com.br.
 *
 * Implantação:
 *   1. No Drive do atendimento@, criar a pasta com o nome de CFG.PASTA e subir os arquivos de ARQ (mesmos nomes).
 *   2. Rodar configurar() uma vez: cria a planilha, confere os arquivos e agenda o acompanhamento diário.
 *   3. Implantar > Nova implantação > App da Web. Executar como: Eu (atendimento@). Quem pode acessar: Qualquer pessoa.
 *   4. Pôr o endereço /exec em ENDPOINT (_dados/materiais_info.py) e rodar _ferramentas/gerar_tudo.py.
 * Arquivo atualizado: substituir na pasta, com o mesmo nome. Não precisa implantar de novo.
 */
var CFG = {
  AVISAR: 'atendimento@soleoconsultoria.com.br',
  REMETENTE: 'atendimento@soleoconsultoria.com.br',
  NOME: 'Soléo Consultoria Empresarial',
  SITE: 'https://www.soleoconsultoria.com.br',
  WHATS: 'https://wa.me/5543991560185',
  PASTA: 'Materiais do site · arquivos',
  TZ: 'America/Sao_Paulo',
  POR_EMAIL_DIA: 6,
  POR_DIA: 300,
  RESERVA_MANHA: 60, // a conta envia 100 e-mails por dia pelo Apps Script; até as 11h, guarda a parte do boletim
  RESERVA_TARDE: 15,
  DIAS_ACOMPANHAR: 2,
  MESES_GUARDA: 24
};
var ABA = 'Pedidos';
var COLS = ['id', 'criado_em', 'material', 'nome', 'email', 'perfil', 'equipe', 'whatsapp', 'pagina', 'origem', 'boletim', 'enviado_em', 'acompanhado_em', 'sair', 'chave', 'conversa'];
var PERFIL = { dono: 'Dono ou sócio', gerente: 'Gerente ou RH', funcionario: 'Funcionário', contador: 'Contador' };

/** material: nome no e-mail, arquivos, material relacionado e pergunta do acompanhamento */
var MAT = {
  'jornada-5x2-empresa': { nome: 'Kit da jornada 5x2 para empresas', arq: ['E1-custo-da-jornada-5x2.xlsx', 'E1-kit-jornada-5x2.docx'], rel: 'planilha-escala-5x2', comece: 'Comece pela aba Funções da planilha, com o número de pessoas e as horas de cada função.', pergunta: 'Conseguiu calcular o custo da nova jornada?' },
  'planilha-escala-5x2': { nome: 'Planilha de escala 5x2', arq: ['G3-escala-5x2.xlsx'], rel: 'jornada-5x2-empresa', comece: 'Comece pela aba Turnos, com os horários e o número de pessoas por dia.', pergunta: 'A escala fechou com a equipe que você tem?' },
  'guia-escala-5x2-funcionario': { nome: 'Guia da escala 5x2 para o funcionário', arq: ['F1-guia-do-funcionario-5x2.pdf', 'F1-confira-suas-horas.xlsx'], rel: 'planilha-escala-5x2', comece: 'Comece pelo guia em PDF e tenha à mão o espelho de ponto do mês.', pergunta: 'O guia respondeu às suas dúvidas?' },
  'simples-dentro-ou-fora-do-das': { nome: 'Simples: CBS e IBS dentro ou fora do DAS', arq: ['E5-simples-dentro-ou-fora-do-das.xlsx', 'E5-guia-decisoes-de-marco.pdf'], rel: 'planilha-fluxo-de-caixa-13-semanas', comece: 'Comece pela aba Clientes, com os maiores compradores e o regime de cada um.', pergunta: 'Qual caminho deixou mais dinheiro na sua simulação?' },
  'triagem-carteira-simples': { nome: 'Triagem da carteira do contador', arq: ['C2-triagem-da-carteira.xlsx'], rel: 'simples-dentro-ou-fora-do-das', comece: 'Comece pela mensagem pronta que pede os dados aos clientes.', pergunta: 'Quantos clientes ficaram com prioridade alta?' },
  'planilha-fluxo-de-caixa-13-semanas': { nome: 'Fluxo de caixa de 13 semanas', arq: ['E2-caixa-13-semanas.xlsx'], rel: 'roteiro-de-cobranca', comece: 'Comece pelos saldos de hoje, na aba Resumo.', pergunta: 'Apareceu alguma semana no vermelho?' },
  'modelos-de-contrato-comentados': { nome: 'Quatro contratos comentados', arq: ['E4-contratos-comentados.docx'], rel: 'roteiro-de-cobranca', comece: 'Comece pelo quadro da primeira página, que mostra quando usar cada contrato.', pergunta: 'Alguma cláusula ficou em dúvida?' },
  'roteiro-de-cobranca': { nome: 'Roteiro de cobrança', arq: ['E6-roteiro-de-cobranca.docx'], rel: 'modelos-de-contrato-comentados', comece: 'Comece separando os títulos vencidos por número de dias de atraso.', pergunta: 'O cliente em atraso respondeu?' },
  'modelo-advertencia-e-suspensao': { nome: 'Advertência e suspensão', arq: ['G1-advertencia-e-suspensao.docx'], rel: 'avaliacao-de-desempenho', comece: 'Comece pelo registro de ocorrência, antes de escolher a medida.', pergunta: 'O material ajudou a conduzir a conversa?' },
  'avaliacao-de-desempenho': { nome: 'Avaliação de desempenho', arq: ['G2-avaliacao-de-desempenho.xlsx', 'G2-formulario-e-comentarios.docx'], rel: 'modelo-advertencia-e-suspensao', comece: 'Comece pela aba Critérios e ajuste os pesos à sua equipe.', pergunta: 'Já marcou a primeira conversa com a equipe?' }
};

function props_() { return PropertiesService.getScriptProperties(); }
function agora_() { return Utilities.formatDate(new Date(), CFG.TZ, 'yyyy-MM-dd HH:mm:ss'); }
function hoje_() { return agora_().slice(0, 10); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function esc_(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
/** tira caracteres de controle e impede que o texto vire fórmula na planilha */
function limpa_(s, n) { s = String(s || '').replace(/[\u0000-\u001F]/g, ' ').trim().slice(0, n); return /^[=+\-@]/.test(s) ? "'" + s : s; }
function primeiro_(nome) { return String(nome).replace(/^'/, '').split(' ')[0]; }
/** quantos e-mails ainda podem sair agora sem tirar a parte do boletim */
function folga_() {
  var h = Number(Utilities.formatDate(new Date(), CFG.TZ, 'yyyy-MM-dd HH').slice(11));
  return MailApp.getRemainingDailyQuota() - (h < 11 ? CFG.RESERVA_MANHA : CFG.RESERVA_TARDE);
}
/** o gatilho diário não enxerga o endereço público: guarda o que o app recebeu em uso */
function url_() {
  var u = '';
  try { u = ScriptApp.getService().getUrl() || ''; } catch (e) {}
  if (/\/exec$/.test(u)) { if (props_().getProperty('URL') !== u) props_().setProperty('URL', u); return u; }
  return props_().getProperty('URL') || u;
}
function aba_() { return SpreadsheetApp.openById(props_().getProperty('SHEET_ID')).getSheetByName(ABA); }

/** Rodar uma vez. Pode rodar de novo: não duplica planilha nem gatilho. */
function configurar() {
  var conta = Session.getEffectiveUser().getEmail();
  if (conta !== CFG.REMETENTE) throw new Error('Rode pela conta ' + CFG.REMETENTE + '. Conta atual: ' + conta);
  var id = props_().getProperty('SHEET_ID');
  if (!id) {
    var ss = SpreadsheetApp.create('Pedidos de materiais do site · Soléo');
    id = ss.getId();
    var sh = ss.getSheets()[0].setName(ABA);
    sh.getRange(1, 1, 1, COLS.length).setValues([COLS]).setFontWeight('bold');
    sh.setFrozenRows(1);
    props_().setProperty('SHEET_ID', id);
  }
  var it = DriveApp.getFoldersByName(CFG.PASTA);
  if (!it.hasNext()) throw new Error('Crie no Drive a pasta "' + CFG.PASTA + '" e suba os arquivos.');
  var pasta = it.next(), falta = [], ids = {};
  Object.keys(MAT).forEach(function (m) {
    MAT[m].arq.forEach(function (n) {
      var f = pasta.getFilesByName(n);
      if (f.hasNext()) ids[n] = f.next().getId(); else falta.push(n);
    });
  });
  if (falta.length) throw new Error('Faltam na pasta: ' + falta.join(', '));
  props_().setProperty('PASTA_ID', pasta.getId());
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('rotinaDiaria').timeBased().everyDays(1).atHour(14).inTimezone(CFG.TZ).create();
  ScriptApp.newTrigger('entregarFila').timeBased().everyHours(1).create();
  Logger.log('Tudo certo: ' + Object.keys(ids).length + ' arquivos. Planilha: https://docs.google.com/spreadsheets/d/' + id + '/edit');
}

function anexos_(m) {
  var pasta = DriveApp.getFolderById(props_().getProperty('PASTA_ID'));
  return MAT[m].arq.map(function (n) {
    var f = pasta.getFilesByName(n);
    if (!f.hasNext()) throw new Error('arquivo ausente: ' + n);
    return f.next().getBlob().setName(n.replace(/^[A-Z]\d-/, ''));
  });
}

// ------------------------------------------------------------------ pedido
function doPost(e) {
  url_();
  var p = (e && e.parameter) || {};
  try { return json_(p.tipo === 'atendimento' ? atendimento_(p) : receber_(p)); } catch (err) {
    console.error(err);
    return json_({ ok: false, erro: 'interno' });
  }
}

function receber_(p) {
  if (p.website) return { ok: true }; // campo-isca: robôs preenchem, pessoas não veem
  if (Number(p.t || 0) < 3000) return { ok: false, erro: 'rapido' };
  var mat = String(p.material || '');
  var nome = limpa_(p.nome, 80), email = String(p.email || '').trim().toLowerCase().slice(0, 120);
  if (!Object.prototype.hasOwnProperty.call(MAT, mat)) return { ok: false, erro: 'material' };
  if (nome.length < 2 || /https?:|www\./i.test(nome)) return { ok: false, erro: 'nome' };
  if (!/^[a-z0-9_][a-z0-9._%+\-]*@[a-z0-9.\-]+\.[a-z]{2,}$/.test(email)) return { ok: false, erro: 'email' };
  if (!Object.prototype.hasOwnProperty.call(PERFIL, String(p.perfil))) return { ok: false, erro: 'perfil' };
  if (p.aceite !== 'sim') return { ok: false, erro: 'aceite' };

  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sh = aba_(), v = sh.getDataRange().getValues(), dia = hoje_(), doEmail = 0, doDia = 0;
    for (var i = v.length - 1; i > 0; i--) {
      if (txtData_(v[i][1]).slice(0, 10) !== dia) break;
      doDia++;
      if (v[i][4] === email) doEmail++;
    }
    if (doEmail >= CFG.POR_EMAIL_DIA) return { ok: false, erro: 'limite' };
    if (doDia >= CFG.POR_DIA) return { ok: false, erro: 'interno' };
    var chave = Utilities.getUuid().replace(/-/g, '');
    var linha = ['m' + chave.slice(0, 8), agora_(), mat, nome, email, String(p.perfil), limpa_(p.equipe, 20), limpa_(p.whatsapp, 25), limpa_(p.pagina, 120), limpa_(p.origem, 40), p.boletim === 'sim' ? 'sim' : '', '', '', '', chave, ''];
    sh.appendRow(linha);
    var n = sh.getLastRow(), fila = folga_() < 1;
    if (!fila) {
      try {
        entregar_(mat, nome, email);
        sh.getRange(n, COLS.indexOf('enviado_em') + 1).setValue(agora_());
      } catch (err) { console.error(err); fila = true; } // fica na planilha e sai em entregarFila()
    }
  } finally { lock.releaseLock(); }
  if (p.perfil !== 'funcionario' && folga_() > 10) { try { avisar_(linha); } catch (err) { console.error(err); } }
  return fila ? { ok: true, fila: true } : { ok: true };
}

/** De hora em hora: envia os pedidos que ficaram sem entrega (cota do dia ou falha), por até sete dias. */
function entregarFila() {
  var lock = LockService.getScriptLock();
  if (!lock.tryLock(5000)) return;
  try {
    var sh = aba_(), v = sh.getDataRange().getValues(), iE = COLS.indexOf('enviado_em'), lim = new Date().getTime() - 7 * 864e5;
    for (var i = 1; i < v.length; i++) {
      if (v[i][iE] || !MAT[v[i][2]] || Utilities.parseDate(txtData_(v[i][1]), CFG.TZ, 'yyyy-MM-dd HH:mm:ss').getTime() < lim) continue;
      if (folga_() < 1) break;
      try { entregar_(v[i][2], v[i][3], v[i][4]); sh.getRange(i + 1, iE + 1).setValue(agora_()); } catch (err) { console.error(err); }
    }
    atAvisarPendentes_(); // Atendimento.gs
  } finally { lock.releaseLock(); }
}

function txtData_(d) { return d instanceof Date ? Utilities.formatDate(d, CFG.TZ, 'yyyy-MM-dd HH:mm:ss') : String(d); }

// ------------------------------------------------------------------ e-mails
function moldura_(corpo) {
  return '<div style="background:#e7ebf2;padding:24px 12px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;margin:0 auto;background:#f5f7fa;border-radius:8px">'
    + '<tr><td style="background:#0b1d40;border-bottom:4px solid #c89f54;border-radius:8px 8px 0 0;padding:20px 26px;font:bold 17px Georgia,serif;color:#ffffff">Soléo Consultoria Empresarial</td></tr>'
    + '<tr><td style="padding:26px;font:16px/1.6 Arial,sans-serif;color:#1c2739">' + corpo + '</td></tr>'
    + '<tr><td style="background:#0b1220;border-radius:0 0 8px 8px;padding:14px 26px;font:12px/1.6 Arial,sans-serif;color:#cbd5e1">Soléo Consultoria Empresarial · CNPJ 68.804.940/0001-77 · www.soleoconsultoria.com.br<br>WhatsApp (43) 99156-0185</td></tr></table></div>';
}
function botao_(url, t) { return '<p style="margin:20px 0"><a href="' + esc_(url) + '" style="display:inline-block;background:#c89f54;border-radius:6px;padding:13px 22px;font:bold 16px Arial,sans-serif;color:#0b1d40;text-decoration:none">' + t + '</a></p>'; }
function envia_(para, assunto, texto, html, extra) {
  var o = { htmlBody: moldura_(html), name: CFG.NOME, replyTo: CFG.REMETENTE };
  for (var k in extra || {}) o[k] = extra[k];
  GmailApp.sendEmail(para, assunto, texto, o);
}

function entregar_(mat, nome, email) {
  var m = MAT[mat], r = MAT[m.rel], ola = 'Olá, ' + primeiro_(nome) + '.', varios = m.arq.length > 1;
  var url = CFG.SITE + '/materiais/' + m.rel + '/';
  var anexo = varios ? 'Os arquivos estão em anexo.' : 'O arquivo está em anexo.';
  var conv = 'Se surgir dúvida ao preencher, responda a este e-mail. A triagem de 5 minutos e a primeira reunião são gratuitas.';
  envia_(email, m.nome + ': o material que você pediu',
    [ola, 'Você pediu o material "' + m.nome + '". ' + anexo, m.comece, conv, 'Também pode ajudar: ' + r.nome + ', em ' + url].join('\n\n'),
    '<p style="margin:0 0 14px">' + esc_(ola) + '</p><p style="margin:0 0 14px">Você pediu o material <b>' + esc_(m.nome) + '</b>. ' + anexo + '</p><p style="margin:0 0 14px">' + esc_(m.comece) + '</p><p style="margin:0">' + conv + '</p>'
    + botao_(CFG.WHATS + '?text=' + encodeURIComponent('Olá! Recebi o material "' + m.nome + '" e quero falar com a consultoria.'), 'Fale conosco')
    + '<p style="margin:0">Também pode ajudar: <a href="' + url + '" style="color:#0b1d40">' + esc_(r.nome) + '</a>.</p>',
    { attachments: anexos_(mat) });
}

function avisar_(l) {
  var c = function (n) { return String(l[COLS.indexOf(n)]).replace(/^'/, ''); };
  var ls = [['Material', MAT[c('material')].nome], ['Nome', c('nome')], ['E-mail', c('email')], ['Perfil', PERFIL[c('perfil')]], ['Equipe', c('equipe')], ['WhatsApp', c('whatsapp')], ['Origem', c('origem')]].filter(function (x) { return x[1]; });
  var pl = 'https://docs.google.com/spreadsheets/d/' + props_().getProperty('SHEET_ID') + '/edit';
  envia_(CFG.AVISAR, 'Material pedido: ' + MAT[c('material')].nome + ' (' + PERFIL[c('perfil')] + ')',
    ls.map(function (x) { return x.join(': '); }).join('\n') + '\n\nPlanilha: ' + pl,
    ls.map(function (x) { return '<p style="margin:0 0 6px"><b>' + x[0] + ':</b> ' + esc_(x[1]) + '</p>'; }).join('') + botao_(pl, 'Abrir a planilha'), { replyTo: c('email') });
}

// ------------------------------------------------------------------ rotina diária: acompanhamento e guarda
function rotinaDiaria() {
  var sh = aba_(), v = sh.getDataRange().getValues(), I = {}, jaFoi = {};
  COLS.forEach(function (c, i) { I[c] = i; });
  v.slice(1).forEach(function (r) { if (r[I.acompanhado_em] || r[I.sair]) jaFoi[r[I.email]] = true; });
  var ate = new Date().getTime() - CFG.DIAS_ACOMPANHAR * 864e5, desde = ate - 5 * 864e5;
  for (var i = v.length - 1; i > 0; i--) { // do pedido mais novo para o mais antigo: um acompanhamento por pessoa
    var r = v[i], q = Utilities.parseDate(txtData_(r[I.criado_em]), CFG.TZ, 'yyyy-MM-dd HH:mm:ss').getTime();
    if (!r[I.enviado_em] || jaFoi[r[I.email]] || !MAT[r[I.material]] || q > ate || q < desde) continue;
    if (folga_() < 10) break;
    jaFoi[r[I.email]] = true;
    try { acompanhar_(r, I); sh.getRange(i + 1, I.acompanhado_em + 1).setValue(agora_()); } catch (err) { console.error(err); }
  }
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try { apagarAntigos_(sh, v, I); atApagarAntigos_(); } finally { lock.releaseLock(); }
}

function acompanhar_(r, I) {
  var m = MAT[r[I.material]], ola = 'Olá, ' + primeiro_(r[I.nome]) + '.';
  var sair = url_() + '?a=sair&k=' + r[I.chave];
  var func = r[I.perfil] === 'funcionario';
  var conv = func ? 'Se ficou alguma dúvida sobre o material, responda a este e-mail.' : 'Se quiser, responda a este e-mail com os seus números ou a sua dúvida. Analisamos e dizemos se há algo a fazer. A triagem de 5 minutos e a primeira reunião são gratuitas.';
  envia_(r[I.email], m.pergunta,
    [ola, 'Há alguns dias enviamos o material "' + m.nome + '". ' + m.pergunta, conv, 'Para não receber mais mensagens sobre os materiais: ' + sair].join('\n\n'),
    '<p style="margin:0 0 14px">' + esc_(ola) + '</p><p style="margin:0 0 14px">Há alguns dias enviamos o material <b>' + esc_(m.nome) + '</b>. ' + esc_(m.pergunta) + '</p><p style="margin:0">' + conv + '</p>'
    + (func ? '' : botao_(CFG.WHATS + '?text=' + encodeURIComponent('Olá! Recebi o material "' + m.nome + '" e quero marcar a primeira conversa.'), 'Marcar a primeira conversa'))
    + '<p style="margin:18px 0 0;font-size:13px;color:#45526a"><a href="' + sair + '" style="color:#45526a">Não quero mais mensagens sobre os materiais</a></p>');
}

/** apaga pedidos com mais de CFG.MESES_GUARDA meses, como diz a Política de Privacidade */
function apagarAntigos_(sh, v, I) {
  var lim = new Date(); lim.setMonth(lim.getMonth() - CFG.MESES_GUARDA);
  var corte = Utilities.formatDate(lim, CFG.TZ, 'yyyy-MM-dd'), n = 0;
  while (n + 1 < v.length && txtData_(v[n + 1][I.criado_em]).slice(0, 10) < corte) n++;
  if (n) sh.deleteRows(2, n);
}

// ------------------------------------------------------------------ saída
/** O link do e-mail abre uma página com botão: leitor automático de e-mail não descadastra ninguém sozinho. */
function doGet(e) {
  var p = (e && e.parameter) || {}, msg = 'Endereço de uso interno do site.';
  if (p.a === 'sair' && /^[a-f0-9]{32}$/.test(p.k || '')) {
    msg = p.ok === '1' ? (sair_(p.k) ? 'Pronto. Você não recebe mais mensagens sobre os materiais.' : 'Não encontramos este cadastro.')
      : 'Confirma que não quer mais receber mensagens sobre os materiais?</p><p><a target="_top" href="' + url_() + '?a=sair&ok=1&k=' + p.k + '" style="display:inline-block;background:#c89f54;color:#0b1d40;font-weight:bold;padding:13px 22px;border-radius:6px;text-decoration:none">Confirmar</a>';
  }
  return HtmlService.createHtmlOutput('<div style="font:18px/1.5 Arial,sans-serif;color:#1c2739;max-width:560px;margin:40px auto;padding:0 20px"><p>' + msg + '</p></div>').setTitle('Materiais · Soléo Consultoria Empresarial').addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function sair_(k) {
  var sh = aba_(), v = sh.getDataRange().getValues(), iK = COLS.indexOf('chave'), iE = COLS.indexOf('email'), iS = COLS.indexOf('sair'), em = '';
  v.forEach(function (r, i) { if (i && r[iK] === k) em = r[iE]; });
  if (!em) return false;
  v.forEach(function (r, i) { if (i && r[iE] === em) sh.getRange(i + 1, iS + 1).setValue(agora_()); });
  return true;
}

/** Envia os dez materiais para o próprio atendimento@, para conferir texto e anexos. */
function testar() { Object.keys(MAT).forEach(function (m) { entregar_(m, 'Teste Interno', CFG.AVISAR); }); }
