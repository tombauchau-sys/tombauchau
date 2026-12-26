try{
(function(){
var D=document,red=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* un seul moment orchestré : le crayon */
requestAnimationFrame(function(){requestAnimationFrame(function(){var o=D.querySelector('.da-open');if(o)o.classList.add('da-drawn')})});
/* progression */
var bar=D.getElementById('da-prog');
if(bar)addEventListener('scroll',function(){var h=D.documentElement;bar.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'},{passive:true});
/* rail */
var links=[].slice.call(D.querySelectorAll('.da-rail a'));
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)links.forEach(function(l){l.classList.toggle('da-on',l.dataset.c===e.target.id)})})},{rootMargin:'-40% 0px -55% 0px'});
D.querySelectorAll('.da-ch').forEach(function(s){io.observe(s)});
/* 100 personnes */
var P=D.getElementById('da-people');if(P){for(var i=0;i<100;i++)P.appendChild(D.createElement('i'));
var dots=P.children;
function state(s){for(var i=0;i<100;i++){dots[i].className=(s>=1&&i<73)?'da-e':(s>=2&&i<76?'da-g':'')}}
state(red?2:0);
var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){D.querySelectorAll('.da-step').forEach(function(x){x.classList.toggle('da-on',x===e.target)});state(+e.target.dataset.s)}})},{rootMargin:'-45% 0px -45% 0px'});
D.querySelectorAll('.da-step').forEach(function(s){so.observe(s)});}
/* piste 1993-2025 */
var sp=D.querySelector('.da-span');if(sp&&!red){sp.style.setProperty('--k',0);new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting){sp.style.setProperty('--k',1);o.disconnect()}})},{threshold:.6}).observe(D.querySelector('.da-track'))}
/* vrai ou faux */
D.querySelectorAll('.da-vf').forEach(function(q){q.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){
  q.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
  var a=q.querySelector('.da-ans');a.hidden=false;
  if(q.dataset.ans==='faux')q.querySelector('.da-stmt').classList.add('da-struck');
  var lead=a.querySelector('b');lead.textContent=(b.dataset.v===q.dataset.ans?'Bien vu : faux.':'Non : c’est faux.');
})})});
})();

}catch(err){if(window.console)console.warn('DA',err)}

/* ouvre automatiquement la partie repliée qui contient l’ancre visée (liens internes, sommaire, recherche) */
try{(function(){
function openFor(id){if(!id)return;var el=document.getElementById(decodeURIComponent(id));if(!el)return;
 var o=false;for(var d=el.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))if(!d.open){d.open=true;o=true}
 if(o){var go=function(){el.scrollIntoView({behavior:'instant'})};setTimeout(go,0);if(document.readyState!=='complete')addEventListener('load',function(){setTimeout(go,60)})}}
openFor(location.hash.slice(1));
addEventListener('hashchange',function(){openFor(location.hash.slice(1))});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)openFor(a.getAttribute('href').slice(1))});
})()}catch(err){if(window.console)console.warn('DA more',err)}

/* Dossier replié : chaque question de recherche montre sa conclusion ; les études s’ouvrent à la demande */
try{(function(){
var D=document;if(!D.querySelector('.da-plis'))return;
D.querySelectorAll('#rq .rq').forEach(function(a){
 var d=D.createElement('details'),s=D.createElement('summary'),n=a.querySelectorAll('.study').length;d.className='pli-in';
 s.textContent=(n>1?'Les '+n+' études':'L’étude')+', leur solidité et ce qui reste inconnu';d.appendChild(s);
 [].slice.call(a.querySelectorAll('.why-b,.studies,.unknown')).forEach(function(x){d.appendChild(x)});a.appendChild(d)});
var b=D.getElementById('tout'),all=function(){return [].slice.call(D.querySelectorAll('details.pli,details.pli-in'))};
b.addEventListener('click',function(){var o=b.getAttribute('aria-pressed')!=='true';all().forEach(function(d){d.open=o});b.setAttribute('aria-pressed',o);b.textContent=o?'Tout replier':'Tout déplier'});
var av;addEventListener('beforeprint',function(){av=all().filter(function(d){return !d.open});av.forEach(function(d){d.open=true})});
addEventListener('afterprint',function(){(av||[]).forEach(function(d){d.open=false})});
})()}catch(err){if(window.console)console.warn('DA plis',err)}
