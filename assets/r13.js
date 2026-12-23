/* Calculadoras dos artigos: custo efetivo do crédito (data-calc="cet") e DAS x regime regular (data-calc="das") e custo de um empregado (data-calc="clt"). */
(function(){
var R=function(v){return v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'})},P=function(v){return (v*100).toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2})+'%'};
function n(f,k){var v=parseFloat(String(f.elements[k].value).replace(',','.'));return isFinite(v)&&v>0?v:0}
function linhas(h,l){return '<table><thead><tr>'+h.map(function(x){return '<th scope="col">'+x+'</th>'}).join('')+'</tr></thead><tbody>'+l.map(function(r){return '<tr'+(r.hl?' class="hl"':'')+'>'+r.map(function(c){return '<td>'+c+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table>'}
function taxa(liq,parc,m){var a=0,b=10,i,x,s;if(parc*m<=liq)return 0;for(i=0;i<200;i++){x=(a+b)/2;s=parc*(1-Math.pow(1+x,-m))/x;if(s>liq)a=x;else b=x}return (a+b)/2}
function cet(f){
 var o=['a','b'].map(function(k){var v=n(f,'valor'),m=Math.round(n(f,'meses')),t=n(f,k+'t')/100,iof=n(f,k+'i'),tar=n(f,k+'f'),s=n(f,k+'s'),p=t?v*t/(1-Math.pow(1+t,-m)):v/m,q=p+s,l=v-tar-iof;
  return {ok:v&&m&&l>0,l:l,q:q,tot:q*m,c:taxa(l,q,m)}});
 if(!o[0].ok||!o[1].ok)return '<p class="v">Preencha o valor, o número de parcelas e custos menores que o valor do empréstimo.</p>';
 var a=o[0],b=o[1],A=Math.pow(1+a.c,12)-1,B=Math.pow(1+b.c,12)-1,hl=['Custo efetivo ao ano',P(A),P(B)];hl.hl=1;
 var d=Math.abs(A-B),t=d<.00005?'As duas propostas custam o mesmo.':'A proposta '+(A<B?'A':'B')+' é mais barata: '+(d*100).toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2})+' pontos a menos ao ano.';
 return linhas(['','Proposta A','Proposta B'],[['Dinheiro que entra',R(a.l),R(b.l)],['Parcela com seguro',R(a.q),R(b.q)],['Total das parcelas',R(a.tot),R(b.tot)],['Custo efetivo ao mês',P(a.c),P(b.c)],hl])+'<p class="v">'+t+'</p>'}
/* Anexos do Simples em 2027 e 2028 (LC 214/2025, anexos XVIII a XXII, com a LC 227/2026): limite, alíquota, dedução, CBS, IBS */
var L=[180000,360000,720000,1800000,3600000],T={
 I:[[4,0,15.33,.17],[7.3,5940,15.33,.17],[9.5,13860,15.33,.17],[10.7,22500,15.33,.17],[14.3,87300,15.33,.17]],
 II:[[4.5,0,13.85,.15],[7.8,5940,13.85,.15],[10,13860,13.85,.15],[11.2,22500,13.85,.15],[14.7,85500,13.85,.15]],
 III:[[6,0,15.43,.17],[11.2,9360,16.91,.19],[13.5,17640,16.41,.19],[16,35640,16.41,.19],[21,125640,15.43,.17]],
 IV:[[4.5,0,21.26,.24],[9,8100,24.73,.27],[10.2,12420,23.74,.26],[14,39780,22.75,.25],[22,183780,21.76,.24]],
 V:[[15.5,0,16.96,.19],[18,4500,16.96,.19],[19.5,9900,17.95,.2],[20.5,17100,18.94,.21],[23,62100,16.96,.19]]};
function das(f){
 var x=f.elements.anexo.value,r=n(f,'rbt'),v=n(f,'rec'),c=n(f,'comp'),b=Math.min(n(f,'b2b'),100)/100,al=.105*(1-n(f,'red')/100);
 if(!v)return '<p class="v">Informe a receita do mês.</p>';
 if(r>3600000)return '<p class="v">Acima de R$ 3,6 milhões em 12 meses, o ICMS, o ISS e o IBS já saem do DAS, e a conta é outra. <a href="/simulador-cbs-ibs/">Use o simulador de CBS e IBS</a> ou fale conosco.</p>';
 var i=0;while(r>L[i])i++;
 var t=T[x][i],e=r?(r*t[0]/100-t[1])/r:t[0]/100,p=e*(t[2]+t[3])/100;
 if(x=='III'&&i==4&&e>.1492537)p=(e-.05)*.2346;if(x=='IV'&&i==4&&e>.125)p=(e-.05)*.3667;
 var A=v-v*e-c*1.105,liq=b*v*(1-p)+(1-b)*v/(1+al),deb=liq*al,cr=c*.105,d2=liq*(e-p),B=liq-d2-c,dif=B-A,hl=['Sobra depois de tributos e compras',R(A),R(B)];hl.hl=1;
 var m=Math.abs(dif)<v*.002?'Os dois caminhos empatam. Decida pelo que os seus clientes empresas pedem e pelo custo de apurar mais dois tributos.':(dif>0?'Recolher por fora deixa ':'Ficar no DAS deixa ')+R(Math.abs(dif))+' a mais por mês, antes do custo de apuração.';
 return linhas(['','Tudo no DAS','CBS e IBS por fora'],[['Alíquota efetiva do DAS',P(e),P(e-p)],['DAS do mês',R(v*e),R(d2)],['CBS e IBS destacados','não há',R(deb)],['Crédito das suas compras','não há',R(cr)],['CBS e IBS a recolher por fora','não há',deb>=cr?R(deb-cr):'crédito de '+R(cr-deb)],['Crédito que o cliente empresa recebe',R(b*v*p),R(b*v*(1-p)*al)],hl])+'<p class="v">'+m+'</p>'}
/* Custo médio mensal de um empregado (página /calculadora-custo-funcionario/); a mesma conta está em ferramentas_empresa.py */
function clt(f){
 var s=n(f,'sal'),g=f.elements.reg.value,c=s/12,t=s/36,b=s+c+t,fg=b*.08,i=g=='s'?0:b*.2,ra=g=='s'?0:b*n(f,'rat')*n(f,'fap')/100,te=g=='p'?b*n(f,'ter')/100:0,mu=f.elements.mul.value=='1'?fg*.4:0,vt=Math.max(0,n(f,'vt')-s*.06),be=vt+n(f,'vr')+n(f,'out'),m=n(f,'mar')/100;
 if(!s)return '<p class="v">Informe o salário.</p>';
 var T=b+fg+i+ra+te+mu+be,q=function(v){return P(v/s)},l=[['Salário bruto',R(s),q(s)],['13º salário',R(c),q(c)],['Terço de férias',R(t),q(t)],['FGTS',R(fg),q(fg)]],h=['Custo médio por mês',R(T),q(T)];h.hl=1;
 if(i)l.push(['INSS da empresa',R(i),q(i)],['RAT com FAP',R(ra),q(ra)]);if(te)l.push(['Terceiros',R(te),q(te)]);if(mu)l.push(['Reserva para a multa do FGTS',R(mu),q(mu)]);if(be)l.push(['Benefícios e outros custos',R(be),q(be)]);l.push(h);
 return linhas(['','Por mês','Do salário'],l)+'<p class="v">Em um ano, são '+R(T*12)+'.'+(m>0&&m<=1?' Com margem de '+P(m)+', a empresa precisa vender '+R(T/m)+' a mais por mês para pagar essa contratação.':'')+'</p>'}
var F={cet:cet,das:das,clt:clt};
[].forEach.call(document.querySelectorAll('form[data-calc]'),function(f){var o=f.querySelector('.r'),u=0,go=function(){o.innerHTML=F[f.dataset.calc](f)};
 f.addEventListener('submit',function(e){e.preventDefault()});f.addEventListener('input',function(){go();if(!u&&window.gtag){u=1;gtag('event','calculadora',{nome:f.dataset.calc})}});go()});
})();
