"""Page « J’ai entendu que… » : des phrases du débat, un verdict, le chiffre et sa limite (31/12/2026).
Rien n’est neuf ici : chaque nombre doit déjà figurer dans le dossier cité, sinon la construction s’arrête."""
import json, re, html as H
from pathlib import Path
HERE = Path(__file__).resolve().parent
V = {'vrai': 'Vrai', 'faux': 'Faux', 'simple': 'Trop simple'}
COUL = {'vrai': '#7FB6A3', 'faux': '#EFA3CB', 'simple': '#F09A3E'}
ACCUEIL = ['dette-par-belge', 'criminalite-explose', 'prix-doubles']
E = H.escape
PH = json.loads((HERE / 'phrases.json').read_text(encoding='utf-8'))
fr = lambda t: re.sub(r' (?=[:;?!»%€])|(?<=«) |(?<=\d) (?=\d{3}(?!\d))', '\u00a0', t)
TITRE = f'Vrai ou faux ? {len(PH)} phrases du débat belge vérifiées'
DESC = 'Dette, chômage, pensions, immigration, impôts, loyers : cherchez la phrase que vous avez entendue. Un verdict, le chiffre, sa source et sa limite.'


def controle(root):
    """Chaque nombre de la réponse et de la limite doit se trouver dans le dossier ; l’ancre doit exister."""
    net = lambda t: re.sub(r'[\s\u00a0\u202f]', '', re.sub(r',\s', ';', H.unescape(re.sub(r'<[^>]+>', '', t))))
    ids, mal = set(), []
    for p in PH:
        page = (root / f'dossier-{p["t"]}.html').read_text(encoding='utf-8')
        corps = net(page) + ''.join(net((root / x).read_text(encoding='utf-8')) for x in p.get('x', []))
        for n in re.findall(r'\d+(?:[,  ]\d+)*', p['s'] + ' ' + p['r'] + ' ' + p['l'] + ' ' + p['src']):
            if not re.search(r'(?<![\d,])' + re.escape(net(n)) + r'(?![\d]|,\d)', corps):
                mal.append((p['id'], n))
        if f'id="{p["a"]}"' not in page:
            mal.append((p['id'], '#' + p['a']))
        if p['id'] in ids or p['v'] not in V:
            mal.append((p['id'], 'identifiant ou verdict'))
        ids.add(p['id'])
    if mal:
        raise SystemExit(f'J’ai entendu que… : à corriger {mal}')


CSS = '''
.en{background:var(--paper);color:var(--ink);padding:clamp(36px,6vh,72px) var(--gut)}.en.lil{background:var(--lilac)}.en.enc{background:var(--ink);color:var(--paper)}
.en-in{max-width:1040px;margin:0 auto}
.en h1{font:400 clamp(54px,9vw,128px)/.92 var(--serif);letter-spacing:-.025em;margin:0}
.en h2{font:400 clamp(32px,4vw,54px)/1.04 var(--serif);margin:0 0 14px;max-width:22ch}
.en p{font-size:18px;line-height:1.55;max-width:62ch;margin:0}
.en-ch{margin:22px 0 0;max-width:720px}.en-ch label{display:block;font:600 18px/1.4 var(--sans);margin:0 0 10px}
.en-ch input{width:100%;box-sizing:border-box;min-height:60px;padding:0 20px;font:400 20px var(--sans);color:var(--ink);background:#fff;border:2px solid var(--ink);border-radius:0}
.en-ch input:focus-visible{outline:3px solid var(--pencil);outline-offset:2px}
.en-f{display:flex;gap:8px;overflow-x:auto;margin:0 calc(-1*var(--gut)) 6px;padding:4px var(--gut) 12px;scrollbar-width:none}.en-f::-webkit-scrollbar{display:none}
.en-f button,.en-b{font:600 16px/1.2 var(--sans);min-height:44px;padding:10px 18px;border:1.5px solid currentColor;border-radius:999px;background:transparent;color:inherit;cursor:pointer;white-space:nowrap}
.en-f button[aria-pressed=true],.en-b:hover,.en-b.pl{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.enc .en-b.pl,.enc .en-b:hover{background:var(--paper);color:var(--ink);border-color:var(--paper)}
.en-n{font-size:16px!important;margin:4px 0 0!important}
.en-l{list-style:none;margin:10px 0 0;padding:0;border-bottom:1.5px solid var(--ink)}
.en-l li{border-top:1.5px solid var(--ink);scroll-margin-top:72px}
.en-l summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:6px 20px;align-items:center;padding:20px 0}
.en-l summary::-webkit-details-marker{display:none}.en-l summary:focus-visible{outline:3px solid var(--pencil);outline-offset:3px}
.en-l h3{font:400 clamp(25px,2.7vw,36px)/1.14 var(--serif);margin:0}
.en-l summary:hover h3{text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:5px}
.en-t{grid-column:1/-1;font:600 15px/1.2 var(--sans)}
.en-o{font:600 16px/1.2 var(--sans);white-space:nowrap;text-decoration:underline;text-underline-offset:4px}details[open]>summary .en-o{visibility:hidden}
.en-r{padding:0 0 28px;max-width:760px}
.en-v{display:inline-block;font:700 22px/1 var(--sans);padding:9px 14px 10px;margin:0 0 14px;color:#1E1914;background:var(--vc)}
.en-r .en-g{font-size:20px;line-height:1.5}.en-r p+p{margin-top:14px}.en-r .en-s{font-size:16px;opacity:.85}
.en-a{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin-top:20px}.en-a a{color:inherit;font:600 17px/1.3 var(--sans);text-underline-offset:4px;padding:10px 0}
.en-q{margin-top:26px;max-width:820px}.en-q .en-p{font:400 clamp(30px,4.2vw,54px)/1.1 var(--serif);max-width:none;min-height:2.2em}
.en-c{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:24px 0 0}.en-c button{padding:10px 6px;min-height:54px;font-size:18px;border-radius:0;white-space:normal}
.en-c button[aria-pressed=true]{background:var(--paper);color:var(--ink)}
.en-q .en-r{padding:24px 0 0}.enc a{color:inherit}
.en-m li{font-size:18px;line-height:1.55;max-width:66ch;margin:0 0 10px}.en-m ul{padding-left:1.1em;margin:16px 0}
@media (min-width:900px){.en-f{flex-wrap:wrap;overflow:visible}}
@media (max-width:640px){details[open]>summary .en-o{display:none}.en h1{font-size:60px}.en-l summary{grid-template-columns:1fr;padding:16px 0}.en-l li{scroll-margin-top:64px}.en-r .en-g{font-size:19px}}
'''


def reponse(p, titres, maj, bouton=True):
    """La réponse, la limite, la source."""
    return (f'<p class="en-v" style="--vc:{COUL[p["v"]]}">{V[p["v"]]}</p><p class="en-g">{E(fr(p["r"]))}</p>'
            f'<p><b>La limite.</b> {E(fr(p["l"]))}</p><p class="en-s">Source : {E(fr(p["src"]))}. {maj[p["t"]]}.</p>'
            f'<div class="en-a">' + (f'<button type="button" class="en-b pl" data-p="{p["id"]}">Envoyer cette réponse</button>' if bouton else '')
            + f'<a href="__{p["t"].upper()}__#{p["a"]}">Voir les données : {E(titres[p["t"]])}</a></div>')


JS = r'''(function(){
var D=document,P=__P__,T={vrai:'Vrai',faux:'Faux',simple:'Trop simple'},C=__C__,U='https://auplusjuste.be/entendu.html';
var li=[].slice.call(D.querySelectorAll('.en-l li')),inp=D.getElementById('enQ'),n=D.getElementById('enN'),vide=D.getElementById('enV'),th='';
function net(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
var STOP=' le la les l un une des de du d a au aux en et est ce c que qu qui on il elle ils y ne n pas plus j ai entendu dans pour par sur son sa ses se s sont ont belgique belge belges explose trop tout tous ',txt=li.map(function(x){var p=P[x.id];return net(p.s+' '+p.k+' '+p.n)});
function mots(q){return net(q).split(' ').filter(function(w){return w.length>2&&STOP.indexOf(' '+w+' ')<0})}
function racine(w){return w.length>5?w.slice(0,Math.max(5,w.length-2)):w}
function filtre(){
  var m=mots(inp.value),notes=txt.map(function(t){return m.filter(function(w){return (' '+t).indexOf(' '+racine(w))>=0}).length}),max=Math.max.apply(0,notes.concat(0)),k=0;
  li.forEach(function(x,i){var ok=(!th||P[x.id].t===th)&&(!m.length||(max>0&&notes[i]===max));x.hidden=!ok;if(ok)k++});
  n.textContent=k+(k>1?' phrases':' phrase');vide.hidden=k>0;
  var q=inp.value.trim();D.getElementById('enS').href='index.html?q='+encodeURIComponent(q);
  D.getElementById('enM').href='mailto:contact@auplusjuste.be?subject='+encodeURIComponent('J’ai entendu que…')+'&body='+encodeURIComponent('La phrase : '+q+'\n\nOù je l’ai entendue (facultatif) : ');
}
inp.addEventListener('input',function(){if(th)choix('');filtre()});
D.querySelector('.en-ch').addEventListener('submit',function(e){e.preventDefault();inp.blur();D.getElementById('liste').scrollIntoView()});
function choix(t){th=t;D.querySelectorAll('.en-f button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.t===t)})}
D.querySelectorAll('.en-f button').forEach(function(b){b.addEventListener('click',function(){inp.value='';choix(b.dataset.t);filtre()})});
function ouvrir(){var x=D.getElementById(decodeURIComponent(location.hash.slice(1)));if(x&&P[x.id]){inp.value='';choix('');filtre();x.querySelector('details').open=true;x.scrollIntoView()}}
addEventListener('hashchange',ouvrir);if(location.hash)ouvrir();

/* La carte à envoyer : la phrase, le verdict, le chiffre, la limite, la source */
function lignes(x,t,w){var L=[],l='';t.split(' ').forEach(function(m){var k=l?l+' '+m:m;if(x.measureText(k).width>w&&l){L.push(l);l=m}else l=k});if(l)L.push(l);return L}
function carte(p){
  var S=1080,H=1350,M=84,W=S-2*M,c=D.createElement('canvas');c.width=S;c.height=H;var x=c.getContext('2d'),F='"Source Sans 3",sans-serif',G='"EB Garamond",serif';
  x.fillStyle='#FFF4E2';x.fillRect(0,0,S,H);x.textBaseline='alphabetic';
  function bloc(t,f,s,i,y,co){x.font=f.replace('$',s);x.fillStyle=co||'#1E1914';lignes(x,t,W).forEach(function(l){y+=i;x.fillText(l,M,y)});return y}
  function haut(t,f,s,i){x.font=f.replace('$',s);return lignes(x,t,W).length*i}
  var ps=112,rs=48,ls=37,s='«\u00a0'+p.s+'\u00a0»';
  function tot(){return 150+haut(s,'400 $px '+G,ps,ps*1.04)+146+haut(p.r,'400 $px '+F,rs,rs*1.32)+30+haut('La limite. '+p.l,'400 $px '+F,ls,ls*1.36)+170}
  while(tot()>H&&ps>56)ps-=4;while(tot()>H&&rs>28){rs-=1;ls=Math.max(25,ls-1)}
  x.font='600 32px '+F;x.fillStyle='#1E1914';x.fillText('J’ai entendu que…',M,112);
  var y=bloc(s,'400 $px '+G,ps,ps*1.04,142);
  y+=54;x.font='700 44px '+F;var w=x.measureText(T[p.v]).width;x.fillStyle=C[p.v];x.fillRect(M,y,w+44,68);x.fillStyle='#1E1914';x.fillText(T[p.v],M+22,y+49);y+=74;
  y=bloc(p.r,'400 $px '+F,rs,rs*1.32,y);y=bloc('La limite. '+p.l,'400 $px '+F,ls,ls*1.36,y+26,'#5C544B');
  x.fillStyle='#1E1914';x.fillRect(M,H-134,W,2);var src='Source : '+p.src,z=25;x.font='400 '+z+'px '+F;while(x.measureText(src).width>W&&z>16){z--;x.font='400 '+z+'px '+F}x.fillText(src,M,H-92);
  x.font='700 38px '+F;var a='Au plus J',b=x.measureText(a).width;x.fillText(a,M,H-40);x.fillStyle='#B02E1B';x.fillText('?',M+b,H-40);b+=x.measureText('?').width;x.fillStyle='#1E1914';x.fillText('ste',M+b,H-40);
  x.font='600 28px '+F;x.textAlign='right';x.fillText('auplusjuste.be',S-M,H-40);return c}
function envoyer(p,b){
  var u=U+'#'+p.id,t='« '+p.s+' » '+T[p.v]+'. '+p.r+' '+u,av=b.textContent;
  function dit(m){b.textContent=m;setTimeout(function(){b.textContent=av},3000)}
  function copier(){if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){dit('Texte copié, image enregistrée')},function(){dit('Image enregistrée')});else dit('Image enregistrée')}
  carte(p).toBlob(function(bl){
    var f;try{f=new File([bl],'au-plus-juste-'+p.id+'.png',{type:'image/png'})}catch(e){}
    var tel=window.matchMedia&&matchMedia('(pointer:coarse)').matches;
    if(tel&&f&&navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],text:t}).catch(function(){});return}
    var a=D.createElement('a');a.href=URL.createObjectURL(bl);a.download='au-plus-juste-'+p.id+'.png';D.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},900);copier()},'image/png')}
D.addEventListener('click',function(e){var b=e.target.closest('[data-p]');if(b)envoyer(P[b.dataset.p],b)});
if(D.fonts&&D.fonts.load)['700 40px "Source Sans 3"','600 40px "Source Sans 3"','400 40px "Source Sans 3"','400 90px "EB Garamond"'].forEach(function(f){D.fonts.load(f)});

/* Cinq phrases à juger */
var Z=D.getElementById('enJ'),ph=Z.querySelector('.en-p'),bs=[].slice.call(Z.querySelectorAll('.en-c button')),rep=Z.querySelector('.en-r'),su=Z.querySelector('.en-x'),et=D.getElementById('enE'),J=[],i=0,ok=0;
function melange(a){for(var k=a.length-1;k>0;k--){var r=Math.floor(Math.random()*(k+1)),v=a[k];a[k]=a[r];a[r]=v}return a}
function tirer(){var a=melange(Object.keys(P)),vus={},r=[],par={vrai:0,faux:0,simple:0};a.forEach(function(k){var p=P[k];if(r.length<5&&!vus[p.t]&&par[p.v]<2){vus[p.t]=1;par[p.v]++;r.push(p)}});return r}
function poser(){var p=J[i];et.textContent='Phrase '+(i+1)+' sur 5';ph.textContent='« '+p.s+' »';rep.innerHTML='';su.hidden=true;Z.querySelector('.en-c').hidden=false;bs.forEach(function(b){b.disabled=false;b.setAttribute('aria-pressed','false')})}
function debut(){J=tirer();i=0;ok=0;poser()}
bs.forEach(function(b){b.addEventListener('click',function(){var p=J[i],bon=b.dataset.v===p.v;if(bon)ok++;bs.forEach(function(x){x.disabled=true});b.setAttribute('aria-pressed','true');
  rep.innerHTML='<p><b>'+(bon?'C’est aussi notre lecture.':'Notre lecture est différente.')+'</b></p>'+D.getElementById(p.id).querySelector('.en-r').innerHTML;su.hidden=false;su.textContent=i<4?'Phrase suivante':'Voir le résultat';su.focus({preventScroll:true})})});
su.addEventListener('click',function(){if(i<0){debut();return}i++;if(i<5){poser();Z.scrollIntoView({block:'nearest'});return}
  et.textContent='Terminé';ph.textContent=ok+' sur 5';Z.querySelector('.en-c').hidden=true;rep.innerHTML='<p>'+(ok>3?'Vous lisez les chiffres de près.':'Ces phrases circulent parce qu’elles paraissent évidentes. C’est tout l’intérêt de les vérifier.')+' Le détail de chaque réponse est dans la liste ci-dessus.</p>';su.textContent='Cinq autres phrases';i=-1});
debut();Z.hidden=false;filtre();
})();'''


def page(titres, maj):
    themes = list(dict.fromkeys(p['t'] for p in PH))
    li = ''.join(f'<li id="{p["id"]}"><details><summary><span class="en-t">{E(titres[p["t"]])}</span><h3>«&nbsp;{E(fr(p["s"]))}&nbsp;»</h3><span class="en-o">Vrai ou faux&nbsp;?</span></summary>'
                 f'<div class="en-r">{reponse(p, titres, maj)}</div></details></li>' for p in PH)
    data = {p['id']: {**{k: p[k] for k in ('id', 't', 'v', 'k')}, **{k: fr(p[k]) for k in ('s', 'r', 'l', 'src')}, 'n': titres[p['t']]} for p in PH}
    c = {k: sum(p['v'] == k for p in PH) for k in V}
    js = JS.replace('__P__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')).replace('__C__', json.dumps(COUL))
    body = f'''<main id="top">
<section class="en lil" aria-labelledby="enH"><div class="en-in"><h1 id="enH">J’ai entendu que…</h1>
<form class="en-ch" role="search"><label for="enQ">Une phrase lue sur un réseau, entendue à table ou à la télévision&nbsp;? Cherchez-la.</label><input id="enQ" type="search" autocomplete="off" enterkeyhint="search" placeholder="dette, chômage, loyers…"></form></div></section>
<section class="en" id="liste" aria-label="Les phrases vérifiées"><div class="en-in">
<div class="en-f" role="group" aria-label="Choisir un sujet"><button type="button" data-t="" aria-pressed="true">Tout</button>{''.join(f'<button type="button" data-t="{t}" aria-pressed="false">{E(titres[t])}</button>' for t in themes)}</div>
<p class="en-n" id="enN" aria-live="polite">{len(PH)} phrases</p>
<div id="enV" hidden style="padding:24px 0"><h2>Cette phrase n’y est pas encore.</h2><p>Elle est peut-être traitée ailleurs sur le site. Sinon, envoyez-la : elle pourra être vérifiée puis ajoutée ici.</p><div class="en-a"><a id="enS" href="index.html">Chercher dans tout le site</a><a id="enM" href="mailto:contact@auplusjuste.be">Envoyer la phrase</a></div></div>
<ul class="en-l">{li}</ul></div></section>
<section class="en enc" aria-labelledby="enJh"><div class="en-in"><h2 id="enJh">Et vous, que répondriez-vous&nbsp;?</h2><p>Cinq phrases tirées au hasard, sur cinq sujets différents. Rien n’est enregistré.</p>
<div class="en-q" id="enJ" hidden><p class="en-n" id="enE" aria-live="polite"></p><p class="en-p"></p><div class="en-c"><button type="button" class="en-b" data-v="vrai">Vrai</button><button type="button" class="en-b" data-v="simple">Trop simple</button><button type="button" class="en-b" data-v="faux">Faux</button></div><div class="en-r" aria-live="polite"></div><p style="margin-top:22px"><button type="button" class="en-b en-x" hidden></button></p></div></div></section>
<section class="en" aria-labelledby="enMh"><div class="en-in en-m"><h2 id="enMh">Comment ces verdicts sont donnés</h2>
<ul><li><b>Vrai</b> : le chiffre confirme la phrase telle qu’elle est dite.</li><li><b>Faux</b> : le chiffre la contredit, ou elle attribue au chiffre autre chose que ce qu’il compte.</li><li><b>Trop simple</b> : elle contient une part de vrai, mais oublie ce qui change la conclusion.</li></ul>
<p>Les phrases sont formulées par Au plus Juste, à partir d’affirmations courantes ; elles ne citent personne. Elles sont choisies pour couvrir les onze dossiers et ne donner raison à aucun camp : {c['vrai']} sont vraies, {c['faux']} fausses et {c['simple']} trop simples. Chaque nombre figure déjà dans le dossier indiqué, avec sa source. Le verdict porte sur le fait énoncé, jamais sur une opinion ni sur la personne qui la défend.</p>
<div class="en-a"><a href="methode.html">La méthode du site</a><a href="mailto:contact@auplusjuste.be?subject=J%E2%80%99ai%20entendu%20que%E2%80%A6">Contester un verdict ou proposer une phrase</a></div></div></section>
</main>
<footer><div class="meta"><span>Au plus Juste · J’ai entendu que…</span><span><a href="__HOME__#dossiers">Tous les dossiers →</a></span></div><div class="wm" aria-hidden="true">Au plus Juste</div></footer>
'''
    return body, js


def accueil():
    """Trois phrases sur l’accueil, une par verdict."""
    par = {p['id']: p for p in PH}
    li = ''.join(f'<li><a href="entendu.html#{i}">«&nbsp;{E(fr(par[i]["s"]))}&nbsp;»<span>Vrai ou faux&nbsp;?</span></a></li>' for i in ACCUEIL)
    return ('<section class="entendu" aria-labelledby="enAh"><div class="in"><h2 id="enAh">J’ai entendu que…</h2>'
            '<p class="qi">Une phrase vous fait hésiter&nbsp;? Voici ce que disent les chiffres, et la réponse à renvoyer.</p>'
            f'<ul>{li}</ul><p class="ea"><a href="entendu.html">Voir les {len(PH)} phrases vérifiées</a></p></div></section>\n')
