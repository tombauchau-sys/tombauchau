/* Commun à toutes les pages : menu mobile, recherche globale (index construit avec le site, sans serveur), sommaire des dossiers */
(function(){
  var D=document,nav=D.querySelector('nav.top');
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* ---------- Menu mobile ---------- */
  if(nav){
    if(!nav.id)nav.id='navtop';
    /* Téléphone : les rubriques restent visibles, sous le pouce ; chacune ouvre son panneau (26/12/2026) */
    var IC={donnees:'<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',dossiers:'<path d="M5 4h14v16H5zM8.5 9h7M8.5 13h7M8.5 17h4"/>',chercher:'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',gouv:'<path d="M3 10l9-6 9 6zM5 20h14M7 10v7M12 10v7M17 10v7"/>',methode:'<path d="M4 12.5l5 5L20 6.5"/>'};
    var tbar=D.createElement('div'),sh=D.createElement('div'),tcur=null;tbar.className='tabs';tbar.setAttribute('role','group');tbar.setAttribute('aria-label','Rubriques');sh.className='sheet';sh.hidden=true;sh.id='sheet';
    function tab(k,l,on){var b=D.createElement('button');b.type='button';b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+IC[k]+'</svg>'+l;if(on)b.className='on';tbar.appendChild(b);return b}
    function shut(back){if(!tcur)return;var c=tcur;tcur=null;sh.hidden=true;c.setAttribute('aria-expanded','false');D.documentElement.classList.remove('sheeton');if(back)c.focus()}
    [].slice.call(nav.querySelectorAll('a[data-dd]')).forEach(function(a,n){
      if(n===2){var s=tab('chercher','Chercher');s.addEventListener('click',function(){shut();open()})}
      var k=a.getAttribute('data-dd').slice(3),p=D.getElementById('dd-'+k),b=tab(k,a.querySelector('.lbl').textContent,a.classList.contains('on'));
      b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','sheet');
      b.addEventListener('click',function(){if(tcur===b){shut(true);return}shut();tcur=b;b.setAttribute('aria-expanded','true');sh.innerHTML='<div class="sheet-in '+(p.classList.contains('cols')?'cols':'')+'"><button type="button" class="sheet-x">Fermer</button>'+p.innerHTML+'</div>';sh.hidden=false;D.documentElement.classList.add('sheeton');sh.querySelector('.sheet-x').focus({preventScroll:true})});
    });
    sh.addEventListener('click',function(e){if(e.target===sh||e.target.closest('.sheet-x'))shut(true);else if(e.target.closest('a'))shut()});
    D.addEventListener('keydown',function(e){if(e.key==='Escape')shut(true)});
    D.body.appendChild(sh);D.body.appendChild(tbar);
    /* Le réglage d’accessibilité ne recouvre plus le texte */
    var ab=D.getElementById('a11y'),mq=matchMedia('(max-width:640px)');
    if(ab){var home=D.createComment('');ab.parentNode.insertBefore(home,ab);
      var put=function(){if(mq.matches)nav.appendChild(ab);else home.parentNode.insertBefore(ab,home)};put();mq.addEventListener('change',function(){put();shut()});
      addEventListener('scroll',function(){ab.classList.toggle('mini',scrollY>200)},{passive:true})}
  }

  /* ---------- Menus déroulants ---------- */
  var dd={touch:function(){return !(window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches)},small:function(){return window.matchMedia&&matchMedia('(max-width:640px)').matches}};
  if(nav){
    var tops=[].slice.call(nav.querySelectorAll('a[data-dd]')),ddCur=null,tm;
    function place(a,p){if(dd.small())return;var r=a.getBoundingClientRect(),nr=nav.getBoundingClientRect(),w=p.offsetWidth,l=r.left-nr.left+r.width/2-w/2;l=Math.max(8,Math.min(l,nr.width-w-8));p.style.left=l+'px'}
    function ddClose(){if(!ddCur)return;ddCur.p.hidden=true;ddCur.a.setAttribute('aria-expanded','false');ddCur=null}
    function ddOpen(a){var p=D.getElementById(a.getAttribute('data-dd'));if(!p)return;if(ddCur&&ddCur.a!==a)ddClose();p.hidden=false;a.setAttribute('aria-expanded','true');ddCur={a:a,p:p};place(a,p)}
    tops.forEach(function(a){var p=D.getElementById(a.getAttribute('data-dd'));if(!p)return;
      a.addEventListener('click',function(e){if(dd.small())return;if(dd.touch()){if(!ddCur||ddCur.a!==a){e.preventDefault();ddOpen(a)}else ddClose()}else ddClose()});
      a.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key===' '){e.preventDefault();ddOpen(a);var f=p.querySelector('a');f&&f.focus()}});
      [a,p].forEach(function(n){n.addEventListener('mouseenter',function(){if(dd.touch()||dd.small())return;clearTimeout(tm);ddOpen(a)});n.addEventListener('mouseleave',function(){if(dd.touch()||dd.small())return;tm=setTimeout(ddClose,220)})});
      p.addEventListener('click',function(e){if(e.target.closest('a'))ddClose()});
      p.addEventListener('focusout',function(e){if(!p.contains(e.relatedTarget)&&e.relatedTarget!==a)ddClose()});
    });
    D.addEventListener('click',function(e){if(ddCur&&!e.target.closest('nav.top'))ddClose()});
    D.addEventListener('keydown',function(e){if(e.key==='Escape'&&ddCur){var a=ddCur.a;ddClose();a.focus()}});
    addEventListener('resize',ddClose);
  }

  /* ---------- Recherche ---------- */
  /* Index chargé à la première ouverture (search-index.json) ; tout se passe dans le navigateur, rien n'est envoyé (15/12/2026) */
  var IDX=(typeof CJS!=='undefined')?CJS:null,N=null,loading=false;
  function norm(s){return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[’'\-]/g,' ')}
  /* Mots vides ignorés dans les questions */
  var STOP={};('le la les l un une des de du d et ou a au aux en dans sur pour par avec sans que qui quoi quel quelle quels quelles est sont ce cet cette ces se sa son ses leur leurs il elle ils elles on y ne pas plus moins combien comment pourquoi quand ou donc mais belgique belge').split(' ').forEach(function(w){STOP[w]=1});
  /* Synonymes : chaque groupe de mots est cherché ensemble (liste relue par la rédaction) */
  var SYN=[['retraite','retraites','pension','pensions','pensionne'],['chomage','chomeur','chomeurs','demandeur d emploi','sans emploi'],['sans papiers','irregulier','irreguliers','regularisation','regulariser'],['smic','salaire minimum','revenu minimum mensuel'],['ecole','ecoles','enseignement','education','eleve','eleves'],['loyer','loyers','location','locataire','locataires'],['impot','impots','taxe','taxes','fiscalite','prelevement','prelevements'],['dette','endettement'],['immigre','immigres','immigration','migrant','migrants','etranger','etrangers'],['refugie','refugies','asile'],['prison','prisons','detenu','detenus','incarceration','peine','peines'],['crime','crimes','criminalite','delinquance','delit','delits'],['pauvre','pauvres','pauvrete','precarite'],['inegalite','inegalites','gini'],['co2','carbone','emission','emissions','gaz a effet de serre'],['electricite','energie'],['hopital','hopitaux','soins','sante'],['tva','taxe sur la valeur ajoutee'],['cpas','revenu d integration'],['premier ministre','gouvernement'],['allocation','allocations','prestation','prestations'],['tabac','fumer','cigarette']];
  var SYNMAP={};SYN.forEach(function(g){g.forEach(function(w){SYNMAP[w]=(SYNMAP[w]||[]).concat(g)})});
  function stem(w){return w.length>4?w.replace(/(aux|eux|s|x)$/,''):w}
  var PHR=Object.keys(SYNMAP).filter(function(w){return w.indexOf(' ')>0}).sort(function(a,b){return b.length-a.length});
  function variants(w){w=w.replace(/_/g,' ');var v=[w.indexOf(' ')<0?stem(w):w];(SYNMAP[w]||SYNMAP[stem(w)]||[]).forEach(function(x){v.push(x.length>4&&x.indexOf(' ')<0?stem(x):x)});return v.filter(function(x,i,a){return a.indexOf(x)===i})}
  function prep(){N=IDX.map(function(e){return [norm(e[0]),norm(e[1]+' '+(e[4]||''))]})}
  function load(cb){if(N){cb();return}if(IDX){prep();cb();return}if(loading)return;loading=true;cnt.textContent='Chargement de l’index…';
    fetch(typeof CJS_URL!=='undefined'?CJS_URL:'search-index.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){IDX=j;prep();loading=false;cb()})
      .catch(function(){loading=false;cnt.textContent='La recherche n’a pas pu être chargée. Rechargez la page pour réessayer.'})}
  var ov=null,inp,res,cnt,sel=-1,last=null,url0=null;
  function hl(t,qs){var n=norm(t),marks=[];qs.forEach(function(q){var i=n.indexOf(q);if(i>=0)marks.push([i,i+q.length])});
    marks.sort(function(a,b){return a[0]-b[0]});var out='',p=0;marks.forEach(function(m){if(m[0]<p)return;out+=esc(t.slice(p,m[0]))+'<mark>'+esc(t.slice(m[0],m[1]))+'</mark>';p=m[1]});return out+esc(t.slice(p))}
  function setUrl(v){try{var u=new URL(location.href);if(v)u.searchParams.set('q',v);else u.searchParams.delete('q');history.replaceState(history.state,'',u)}catch(e){}}
  function run(){
    if(!N){load(run);return}
    var raw=inp.value.trim(),q=norm(raw).trim();setUrl(raw);
    PHR.forEach(function(ph){if((' '+q+' ').indexOf(' '+ph+' ')>=0)q=q.split(ph).join(ph.replace(/ /g,'_'))});
    var ws=q.split(/\s+/).filter(function(w){return (w.length>1||/\d/.test(w))&&!STOP[w]});
    if(!ws.length&&q)ws=q.split(/\s+/).filter(function(w){return w.length>1});
    res.innerHTML='';sel=-1;
    if(!ws.length){cnt.textContent='Tapez un mot ou une question : dette, retraite, loyers, sans-papiers, Gini…';return}
    var V=ws.map(variants),marksQ=[].concat.apply([],V);
    var hits=[];
    N.forEach(function(n,i){var s=0,m=0;
      for(var k=0;k<V.length;k++){var best=0;
        for(var j=0;j<V[k].length;j++){var w=V[k][j],a=n[0].indexOf(w),b=n[1].indexOf(w),sc=0;
          if(a===0)sc=6;else if(a>0)sc=/\s/.test(n[0][a-1])?4:2;else if(b>=0)sc=1;
          if(j>0)sc=sc*0.8;if(sc>best)best=sc}
        if(best>0){m++;s+=best}}
      if(!m)return;
      var k3=IDX[i][3];s+=k3==='Dossier'?2:k3==='Source'?-1.5:0;
      hits.push([m,s,i])});
    var full=hits.filter(function(h){return h[0]===V.length}).length;
    if(full)hits=hits.filter(function(h){return h[0]===V.length});
    else if(V.length>2)hits=hits.filter(function(h){return h[0]>=Math.ceil(V.length/2)});
    hits.sort(function(a,b){return b[0]-a[0]||b[1]-a[1]||a[2]-b[2]});
    hits.slice(0,40).forEach(function(h,j){var e=IDX[h[2]],li=D.createElement('li');
      li.innerHTML='<a href="'+esc(e[2])+'" id="cjs-r'+j+'" role="option"><b><span class="k">'+esc(e[3])+'</span>'+hl(e[0],marksQ)+'</b>'+(e[1]?'<small>'+hl(e[1].length>170?e[1].slice(0,170)+'…':e[1],marksQ)+'</small>':'')+'</a>';
      res.appendChild(li)});
    var lab=hits.length?(hits.length>40?'40 premiers résultats sur '+hits.length:hits.length+(hits.length>1?' résultats':' résultat')):'Aucun résultat. Essayez un autre mot, ou consultez le lexique.';
    if(hits.length&&!full)lab+=' (contenant une partie seulement de vos mots)';
    cnt.textContent=lab;
  }
  function move(d){var a=res.querySelectorAll('a');if(!a.length)return;if(sel>=0)a[sel].removeAttribute('aria-selected');sel=(sel+d+a.length)%a.length;a[sel].setAttribute('aria-selected','true');a[sel].scrollIntoView({block:'nearest'});inp.setAttribute('aria-activedescendant',a[sel].id)}
  function build(){
    ov=D.createElement('div');ov.className='cjs';ov.hidden=true;ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');ov.setAttribute('aria-label','Rechercher dans Au plus Juste');
    ov.innerHTML='<div class="cjs-box"><div class="cjs-top"><label for="cjs-q">Rechercher dans le site</label><input id="cjs-q" type="search" autocomplete="off" placeholder="Rechercher un chiffre, une mesure, un auteur…" role="combobox" aria-expanded="true" aria-controls="cjs-res" aria-autocomplete="list"><button type="button" class="cjs-x">Fermer</button></div><ul class="cjs-res" id="cjs-res" role="listbox" aria-label="Résultats"></ul><p class="cjs-n" aria-live="polite"></p></div>';
    D.body.appendChild(ov);inp=ov.querySelector('input');res=ov.querySelector('.cjs-res');cnt=ov.querySelector('.cjs-n');
    inp.addEventListener('input',run);
    inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();move(1)}else if(e.key==='ArrowUp'){e.preventDefault();move(-1)}else if(e.key==='Enter'){var a=res.querySelectorAll('a');if(a.length){e.preventDefault();(a[sel>=0?sel:0]).click()}}});
    ov.addEventListener('click',function(e){if(e.target===ov||e.target.closest('.cjs-x'))close();else if(e.target.closest('.cjs-res a'))close(true)});
    ov.addEventListener('keydown',function(e){if(e.key==='Escape')close();if(e.key==='Tab'){var f=[inp,ov.querySelector('.cjs-x')].concat([].slice.call(res.querySelectorAll('a')));var i=f.indexOf(D.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&i===f.length-1){e.preventDefault();f[0].focus()}}});
  }
  function open(v){if(!ov)build();last=D.activeElement;ov.hidden=false;D.documentElement.style.overflow='hidden';if(typeof v==='string')inp.value=v;inp.focus();inp.select();run()}
  function close(nav){if(!ov||ov.hidden)return;ov.hidden=true;D.documentElement.style.overflow='';if(!nav)setUrl('');if(!nav&&last&&last.focus)last.focus()}
  if(nav){
    var sb=D.createElement('button');sb.type='button';sb.className='cjs-btn';sb.setAttribute('aria-label','Rechercher dans le site (raccourci : /)');sb.title='Rechercher (/)';
    sb.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>';
    sb.addEventListener('click',open);nav.appendChild(sb);
    D.querySelectorAll('[data-search]').forEach(function(b){b.addEventListener('click',open)});
    var rp=D.getElementById('rkPlus');if(rp)rp.addEventListener('click',function(){var c=D.getElementById('rkL').classList.toggle('court');rp.textContent=c?'Voir les 27 pays':'Réduire la liste';rp.setAttribute('aria-expanded',!c)});
    D.addEventListener('keydown',function(e){if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test((e.target.tagName||''))&&!e.target.isContentEditable){e.preventDefault();open()}});
    /* lien partageable : auplusjuste.be/?q=loyers ouvre la recherche */
    try{var q0=new URLSearchParams(location.search).get('q');if(q0)open(q0)}catch(e){}
  }

  /* ---------- Sommaire collant des dossiers ---------- */
  var hero=D.querySelector('section.hero#dossier');
  if(hero&&nav){
    var parts=[];
    function add(el,label){if(el&&label&&!parts.some(function(p){return p.el===el}))parts.push({el:el,label:label})}
    add(D.querySelector('section.seuil'),'Le pari');
    add(D.querySelector('section.twomin'),'L’essentiel en deux minutes');
    D.querySelectorAll('.sommaire .cards a[href^="#"]').forEach(function(a){var t=D.getElementById(a.getAttribute('href').slice(1)),h=a.querySelector('h3');if(t&&h)add(t,h.textContent.trim())});
    add(D.getElementById('histoire'),'L’histoire');
    add(D.getElementById('recherche'),'Ce que dit la recherche');
    add(D.getElementById('europe'),'Et ailleurs en Europe ?');
    add(D.getElementById('decision'),'Ce que peuvent faire les pouvoirs publics');
    add(D.getElementById('penseurs'),'Les grands penseurs');
    add(D.getElementById('lectures'),'Lectures et débats');
    add(D.querySelector('section.cite'),'Citer ce dossier');
    parts=parts.filter(function(p){return p.el});
    parts.sort(function(a,b){return a.el.compareDocumentPosition(b.el)&Node.DOCUMENT_POSITION_FOLLOWING?-1:1});
    if(parts.length>2){
      parts.forEach(function(p,i){if(!p.el.id)p.el.id='part-'+(i+1)});
      var tb=D.createElement('div');tb.className='cj-toc';
      var list=parts.map(function(p,i){return '<li><a href="#'+p.el.id+'"><em>'+(i+1)+'</em>'+esc(p.label)+'</a></li>'}).join('');
      tb.innerHTML='<button type="button" aria-expanded="false" aria-controls="cj-toc-l"><b>Sommaire</b><span>'+esc(parts[0].label)+'</span><i aria-hidden="true">▾</i></button><ol id="cj-toc-l" hidden>'+list+'</ol><div class="bar" aria-hidden="true"></div>';
      nav.parentNode.insertBefore(tb,nav.nextSibling);
      var side=D.createElement('nav');side.className='cj-side';side.setAttribute('aria-label','Sommaire du dossier');side.innerHTML='<p>Dans ce dossier</p><ol>'+list+'</ol>';
      D.body.appendChild(side);
      var btn=tb.querySelector('button'),ol=tb.querySelector('ol'),cur=tb.querySelector('button span'),bar=tb.querySelector('.bar');
      function setOpen(o){ol.hidden=!o;btn.setAttribute('aria-expanded',o)}
      btn.addEventListener('click',function(){setOpen(ol.hidden)});
      ol.addEventListener('click',function(e){if(e.target.closest('a'))setOpen(false)});
      D.addEventListener('keydown',function(e){if(e.key==='Escape'&&!ol.hidden){setOpen(false);btn.focus()}});
      var links=[].slice.call(D.querySelectorAll('.cj-toc ol a,.cj-side ol a')),idx=-1,tick=false;
      function upd(){tick=false;var y=innerHeight*0.35,k=0;
        for(var i=0;i<parts.length;i++){if(parts[i].el.getBoundingClientRect().top<=y)k=i}
        if(k!==idx){idx=k;cur.textContent=(k+1)+'/'+parts.length+' · '+parts[k].label;links.forEach(function(a){a.setAttribute('aria-current',a.getAttribute('href')==='#'+parts[k].el.id?'true':'false')})}
        var h=D.documentElement,m=h.scrollHeight-innerHeight;bar.style.transform='scaleX('+(m>0?Math.min(1,h.scrollTop/m):0)+')';
      }
      addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});
      addEventListener('resize',upd);upd();
    }
  }
  /* ---------- Tableaux trop larges : cartes empilées sur mobile ---------- */
  function stack(){
    if(innerWidth>640)return;
    D.querySelectorAll('table').forEach(function(t){
      if(t.classList.contains('stk')||t.closest('.cj-data,.cjs'))return;
      var p=t.parentElement;if(!p||t.scrollWidth<=p.clientWidth+2)return;
      var hs=[].map.call(t.querySelectorAll('thead th'),function(h){return h.textContent.trim()});
      if(!hs.length||hs.length>8)return;
      t.querySelectorAll('tbody tr').forEach(function(r){var i=0;[].forEach.call(r.children,function(c){var span=+c.getAttribute('colspan')||1;if(!c.hasAttribute('data-label'))c.setAttribute('data-label',hs[i]||'');i+=span})});
      t.classList.add('stk');
    });
  }
  stack();setTimeout(stack,800);addEventListener('resize',function(){clearTimeout(stack.t);stack.t=setTimeout(stack,200)});
  new MutationObserver(function(m){if(innerWidth<=640&&m.some(function(x){return x.addedNodes.length})){clearTimeout(stack.u);stack.u=setTimeout(stack,150)}}).observe(D.body,{childList:true,subtree:true});
})();

/* Signature visuelle de la page d’entrée, reprise sur tout le site :
   - le logo « Au plus J?ste » en pied de page, dont le « ? » se retourne en « u » quand on arrive au bout de la page ;
   - des nuages qui dérivent derrière la question d’ouverture de chaque dossier. */
(function(){
  var D=document,calm=function(){return D.documentElement.classList.contains('calm')||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)};
  D.querySelectorAll('.wm').forEach(function(w){
    if(w.querySelector('.q')||!/Au plus\s+Juste/.test(w.textContent))return;
    w.innerHTML='Au plus J<span class="q"><i class="qq">?</i><i class="uu">u</i></span>ste';
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){w.classList.toggle('flip',e.isIntersecting&&e.intersectionRatio>.5)})},{threshold:[0,.5,1]});io.observe(w)}
    else w.classList.add('flip');
  });
  var CLOUD='M0 30 Q-4 6 22 8 Q30 -14 56 -2 Q76 -14 90 8 Q116 6 110 30 Z';
  D.querySelectorAll('section.seuil').forEach(function(s){
    var c=D.createElement('div');c.className='cj-clouds';c.setAttribute('aria-hidden','true');
    c.innerHTML=[['a',.9,18],['b',.62,64],['c',.75,82]].map(function(p){return '<svg class="cl '+p[0]+'" style="top:'+p[2]+'%" viewBox="-6 -18 124 52" width="'+Math.round(170*p[1])+'"><path d="'+CLOUD+'"/></svg>'}).join('');
    s.insertBefore(c,s.firstChild);
  });
})();
