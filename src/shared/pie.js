/* Camemberts : dépenses publiques et détenteurs de la dette (dossier Finances, fiches pays, comparaison de deux pays).
   Une part = {n:nom, d:précision, c:couleur, v:valeur}. Les valeurs déjà en % du total sont affichées telles quelles ; les autres sont rapportées à leur somme. */
var CJPie=(function(){
  var D=document,NS='http://www.w3.org/2000/svg';
  function f1(v){return v.toLocaleString('fr-BE',{minimumFractionDigits:1,maximumFractionDigits:1})}
  function shares(S){var t=S.reduce(function(a,s){return a+(s.v>0?s.v:0)},0);return S.map(function(s){return s.v==null||!t?null:Math.abs(t-100)<.5?Math.max(s.v,0):Math.max(s.v,0)/t*100})}
  function el(n,a,t){var e=D.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(t!=null)e.textContent=t;return e}
  /* Dessine un camembert dans host ; renvoie les parts en % */
  function draw(host,S,title){
    var P=shares(S),T=P.reduce(function(x,v){return x+(v||0)},0),s=el('svg',{viewBox:'0 0 320 320',role:'img','aria-label':title+' : '+S.map(function(x,i){return P[i]==null?'':x.n+' '+f1(P[i])+' %'}).filter(Boolean).join(', ')}),a=-Math.PI/2,R=116;
    function pt(r,t){return (160+r*Math.cos(t)).toFixed(2)+' '+(160+r*Math.sin(t)).toFixed(2)}
    S.forEach(function(x,i){if(!P[i])return;var w=P[i]/T*2*Math.PI,b=a+w,m=a+w/2;
      var p=P[i]>99.99?el('circle',{cx:160,cy:160,r:R}):el('path',{d:'M160 160L'+pt(R,a)+'A'+R+' '+R+' 0 '+(w>Math.PI?1:0)+' 1 '+pt(R,b)+'Z'});
      p.setAttribute('fill',x.c);p.setAttribute('class','pz');p.setAttribute('data-i',i);p.appendChild(el('title',{},x.n+' : '+f1(P[i])+' %'));s.appendChild(p);
      if(P[i]>=3.8){var q=pt(R+21,m).split(' ');s.appendChild(el('text',{x:q[0],y:q[1],'text-anchor':'middle','dominant-baseline':'central','class':'pzt'},f1(P[i])))}
      a=b});
    host.innerHTML='';host.appendChild(s);return P;
  }
  function lit(root){function on(i){root.querySelectorAll('.pz').forEach(function(p){p.classList.toggle('dim',i!=null&&p.getAttribute('data-i')!==i)});root.querySelectorAll('tr[data-i]').forEach(function(r){r.classList.toggle('on',i!=null&&r.getAttribute('data-i')===i)})}
    root.addEventListener('pointerover',function(e){var t=e.target.closest&&e.target.closest('[data-i]');on(t?t.getAttribute('data-i'):null)});
    root.addEventListener('pointerleave',function(){on(null)})}
  /* cols : [{h:'Part', v:[valeurs déjà mises en forme]}] */
  function table(host,cap,S,cols){
    host.innerHTML='<table class="pzl"><caption>'+cap+'</caption><thead><tr><th scope="col">Poste</th>'+cols.map(function(c){return '<th scope="col">'+c.h+'</th>'}).join('')+'</tr></thead><tbody>'+
      S.map(function(x,i){return '<tr data-i="'+i+'"><th scope="row"><i style="background:'+x.c+'"></i><span>'+x.n+(x.d?'<small>'+x.d+'</small>':'')+'</span></th>'+cols.map(function(c){return '<td>'+c.v[i]+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table>';
  }
  function pct(v){return v==null?'—':f1(v)+' %'}
  function diff(a,b){if(a==null||b==null)return '—';var e=Math.round((a-b)*10)/10;return (e>0?'+':e<0?'−':'')+f1(Math.abs(e))+' pt'}
  /* Camembert avec choix de l’année. o={years, get(y), title(y), cap(y), base, extra(y)} */
  function mount(root,o){
    root.classList.add('pzb');root.innerHTML='<div class="pzy"></div><div class="pzr"><div class="pzg"></div><div class="pzd"></div></div>';
    var Y=o.years,yh=root.querySelector('.pzy'),g=root.querySelector('.pzg'),d=root.querySelector('.pzd');
    function show(y){var S=o.get(y),P=draw(g,S,o.title(y)),b=shares(o.get(o.base));
      table(d,o.cap(y),S,[{h:'Part',v:P.map(pct)},{h:'Depuis '+o.base,v:P.map(function(p,i){return y===o.base?'—':diff(p,b[i])})}]);
      yh.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',+x.textContent===y?'true':'false')});var out=yh.querySelector('output');if(out)out.textContent=y}
    if(Y.length<=6){yh.setAttribute('role','group');yh.setAttribute('aria-label','Année');Y.forEach(function(y){var b=D.createElement('button');b.type='button';b.textContent=y;b.onclick=function(){show(y)};yh.appendChild(b)})}
    else{var id=root.id+'Y';yh.innerHTML='<label for="'+id+'">Année</label><input type="range" id="'+id+'" min="'+Y[0]+'" max="'+Y[Y.length-1]+'" step="1" value="'+Y[Y.length-1]+'"><output for="'+id+'"></output>';yh.querySelector('input').oninput=function(){show(+this.value)}}
    lit(root);show(Y[Y.length-1]);
  }
  return {draw:draw,table:table,mount:mount,shares:shares,pct:pct,diff:diff,lit:lit};
})();
