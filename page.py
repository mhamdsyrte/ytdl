# -*- coding: utf-8 -*-
PAGE = r"""<!doctype html><html lang=ar dir=rtl><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name=theme-color content=#0b0d12><title>YT</title>
<style>
:root{--bg:#0b0d12;--s1:#141821;--s2:#1d2230;--s3:#2a3042;--tx:#eef1f8;--mu:#8d96ab;--ac:#ff4d5e;--g:linear-gradient(135deg,#ff4d5e,#ff9142)}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:auto;background:var(--bg);color:var(--tx);font-family:system-ui,sans-serif;padding:14px 14px 100px;max-width:620px}
h1{font-size:22px;margin:6px 2px 14px;display:flex;align-items:center;gap:10px}
h1 i{width:34px;height:34px;border-radius:11px;background:var(--g);display:grid;place-items:center;font-style:normal;font-size:18px}
h3{margin:0 0 10px;font-size:15px;color:var(--mu)}small{color:var(--mu)}
.cd{background:var(--s1);border-radius:22px;padding:16px;margin:12px 0;box-shadow:0 6px 24px #0006}
.in{display:flex;gap:8px;background:var(--s2);border-radius:18px;padding:6px 6px 6px 14px;align-items:center}
.in input{flex:1;background:0;border:0;color:var(--tx);font-size:16px;padding:10px 0;outline:0;min-width:0}
.bt{background:var(--g);color:#fff;border:0;border-radius:14px;padding:12px 18px;font-weight:700;font-size:15px}
.bt.g{background:var(--s3)}.bt.w{width:100%;padding:15px;font-size:16px;margin-top:14px;box-shadow:0 8px 22px #ff4d5e44}
.tb{position:relative;border-radius:16px;overflow:hidden;aspect-ratio:16/9;background:var(--s2)}
.tb img{width:100%;height:100%;object-fit:cover;display:block}
.tb b{position:absolute;bottom:6px;left:6px;background:#000b;padding:2px 7px;border-radius:8px;font-size:12px}
.tt{font-weight:700;font-size:17px;line-height:1.45;margin:12px 0 4px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.sg{display:flex;background:var(--s2);border-radius:16px;padding:4px;margin:14px 0}
.sg span{flex:1;text-align:center;padding:11px;border-radius:12px;font-weight:600;color:var(--mu)}.sg .on{background:var(--g);color:#fff}
.cs{display:flex;flex-wrap:wrap;gap:8px}
.ch{padding:9px 14px;border-radius:14px;background:var(--s2);border:1.5px solid transparent;font-size:14px}
.ch.on{border-color:var(--ac);background:#ff4d5e22}
.rw{margin:14px 0}.rw>b{display:block;font-size:14px;margin-bottom:8px}
.lr{display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid var(--s2)}
.lr .tb{width:110px;flex:none;border-radius:12px}.lr span{flex:1;font-size:14px;line-height:1.4}
select{background:var(--s2);color:var(--tx);border:0;border-radius:14px;padding:12px;font-size:15px;width:100%;margin-top:8px}
.jc{display:flex;gap:12px;background:var(--s1);border-radius:20px;padding:12px;margin:10px 0}
.jc .tb{width:96px;flex:none;align-self:flex-start;border-radius:14px}.ji{flex:1;min-width:0}
.ji b{font-size:14px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ji small{display:block;margin:5px 0}
.pb{height:7px;background:var(--s3);border-radius:4px;overflow:hidden}.pb i{display:block;height:100%;background:var(--g);transition:width .4s}
.ac button{background:var(--s3);color:var(--tx);border:0;border-radius:11px;padding:7px 12px;margin:8px 0 0 6px;font-size:13px}
nav{position:fixed;bottom:12px;left:14px;right:14px;max-width:592px;margin:auto;display:flex;background:#1d2230ee;backdrop-filter:blur(14px);border-radius:24px;padding:6px;box-shadow:0 10px 30px #000a;z-index:30}
nav button{flex:1;background:0;border:0;color:var(--mu);padding:9px;border-radius:18px;font-size:12px}
nav button span{display:block;font-size:20px}nav .on{background:var(--s3);color:var(--tx)}
#t{position:fixed;bottom:96px;left:14px;right:14px;background:#2a3042;padding:12px;border-radius:14px;display:none;text-align:center;z-index:40}
#bd{display:none;position:fixed;inset:0;background:#000b;z-index:19}
#cx{display:none;float:left}
.sh #bd{display:block}.sh #cx{display:inline-block}.sh nav,.sh #hero,.sh #p0>.cd:not(#f){display:none}
.sh #f{position:fixed;left:0;right:0;bottom:0;margin:0;border-radius:28px 28px 0 0;max-height:92vh;overflow:auto;z-index:20}
.sp{display:inline-block;width:15px;height:15px;border:3px solid var(--s3);border-top-color:var(--ac);border-radius:50%;animation:r 1s linear infinite;vertical-align:middle}
@keyframes r{to{transform:rotate(360deg)}}
</style>
<div id=bd onclick=closeSh()></div>
<div id=p0>
<h1 id=hero><i>⬇</i>محمّل الفيديو</h1>
<div class=cd><div class=in><input id=u placeholder="الصق رابطاً أو اكتب للبحث" autocomplete=off><button class=bt onclick=getInfo()>جلب</button></div><small id=m></small></div>
<div class=cd id=f style=display:none>
<span class=ch id=cx onclick=closeSh()>✕</span>
<div class=tb><img id=th><b id=du></b></div><div class=tt id=ti></div><small id=by></small>
<div class=sg id=sg></div><div id=op></div><button class="bt w" id=go onclick=go()></button></div>
<div class=cd id=ls style=display:none><b id=lt></b><br><small>اضغط العنوان لفتح خياراته، أو حدّد وحمّل دفعة واحدة</small><div id=le></div>
<div class=cs style=margin-top:10px><span class=ch onclick=selAll(1)>الكل</span><span class=ch onclick=selAll(0)>لا شيء</span></div>
<select id=lm><option value=v>🎬 فيديو + صوت</option><option value=a>🎧 صوت فقط</option></select>
<select id=lh><option value=0>أعلى جودة</option><option value=1080>1080p</option><option value=720>720p</option><option value=480>480p</option><option value=360>360p</option></select>
<button class="bt w" onclick=dlSel()>⬇ تحميل المحدد</button></div>
</div>
<div id=p1 style=display:none><h1><i>📥</i>التحميلات</h1>
<div class=cs><span class=ch onclick="api('/api/resumeall').then(poll)">▶ استئناف الكل</span><span class=ch onclick="api('/api/clear').then(poll)">🧹 مسح المنتهي</span></div>
<div id=jl></div><div id=em class=cd style=text-align:center><small>لا توجد تحميلات بعد</small></div></div>
<div id=p2 style=display:none><h1><i>⚙️</i>الإعدادات</h1>
<div class=cd><h3>مجلد الحفظ</h3><div id=dir style=word-break:break-all></div><small id=fr></small>
<div class=cs style=margin-top:12px><button class=bt onclick="api('/api/pick')">📂 اختيار من الملفات</button><button class="bt g" onclick=rf()>تلقائي</button><button class="bt g" onclick=cl()>🧹 حذف المؤقت</button></div></div>
<div id=opts></div>
<div class=cd><h3>المكتبة</h3><div id=ver></div><small id=up></small><br><button class="bt g" style=margin-top:10px onclick=upd()>تحقق من التحديث الآن</button></div></div>
<div id=t></div>
<nav><button id=n0 class=on onclick=tab(0)><span>⬇️</span>تحميل</button><button id=n1 onclick=tab(1)><span>📥</span>التحميلات</button><button id=n2 onclick=tab(2)><span>⚙️</span>الإعدادات</button></nav>
<script>
const $=x=>document.getElementById(x);let I,L,T,ST={},cur=0,mode='v',hs=0,lg='',kd='m4a',sb=[],emb=false,shr=0;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const mb=n=>n>=1073741824?(n/1073741824).toFixed(1)+'GB':n>=1048576?(n/1048576).toFixed(1)+'MB':n>=1024?(n/1024).toFixed(0)+'KB':n?Math.round(n)+'B':'';
const tm=n=>{n=Math.floor(n||0);const h=Math.floor(n/3600),m=Math.floor(n%3600/60),s=n%60,p=x=>String(x).padStart(2,'0');return(h?h+':'+p(m):m)+':'+p(s)};
const LN={ar:'العربية',en:'English',fr:'Français',es:'Español',de:'Deutsch',ru:'Русский',tr:'Türkçe',hi:'हिन्दी',ja:'日本語',ko:'한국어',pt:'Português',it:'Italiano',id:'Indonesia',zh:'中文',ur:'اردو',fa:'فارسی'};
const ln=c=>LN[c.split('-')[0]]||c;
const S={queued:'بالانتظار',downloading:'يحمّل',processing:'معالجة',done:'تم ✅',paused:'متوقف',error:'فشل'};
const OPT=[['التخزين',[['subdir','تنظيم الملفات',[['none','بدون'],['type','فيديو/صوت'],['uploader','حسب القناة']]],['minfree','أقل مساحة حرة',[[0,'بلا حد'],[500,'500MB'],[1024,'1GB'],[2048,'2GB'],[5120,'5GB']]]]],
['التحميل',[['mode','النوع الافتراضي',[['v','فيديو'],['a','صوت']]],['h','الجودة الافتراضية',[['0','الأعلى'],['1080','1080p'],['720','720p'],['480','480p'],['360','360p']]],['container','صيغة الفيديو',[['mkv','MKV'],['mp4','MP4']]],['parallel','تحميلات متزامنة',[[1,'1'],[2,'2'],[3,'3'],[4,'4']]],['after','بعد البدء من مشاركة',[['hide','العودة للتطبيق السابق'],['stay','البقاء هنا']]]]],
['الشبكة',[['wifi','الشبكة المسموحة',[[false,'أي شبكة'],[true,'Wi-Fi فقط']]],['limit','حد السرعة',[[0,'بلا حد'],[512,'512KB/s'],[1024,'1MB/s'],[2048,'2MB/s'],[5120,'5MB/s']]],['frag','اتصالات متوازية',[[1,'1'],[2,'2'],[4,'4'],[8,'8']]],['retries','إعادة المحاولة',[[3,'3'],[10,'10'],[20,'20']]],['timeout','مهلة الاتصال',[[15,'15ث'],[30,'30ث'],[60,'60ث']]]]],
['التحديث التلقائي',[['autoupd','فحص تحديث yt-dlp',[['off','متوقف'],['launch','كل تشغيل'],['daily','يومياً'],['weekly','أسبوعياً']]]]]];
function toast(t){const e=$('t');e.textContent=t;e.style.display='block';clearTimeout(e.k);e.k=setTimeout(()=>e.style.display='none',3000)}
async function api(p,d){const r=await fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d||{})});const j=await r.json();if(j.error)throw j.error;return j}
function tab(n){cur=n;for(let i=0;i<3;i++){$('p'+i).style.display=i==n?'block':'none';$('n'+i).className=i==n?'on':''}if(n==2)loadSet();if(n==1)poll()}
window.onBack=()=>{if(shr){closeSh();return true}if(cur){tab(0);return true}return false};
function closeSh(){shr=0;document.body.classList.remove('sh');$('f').style.display='none';location.hash='';api('/api/hide').catch(()=>{})}
async function getInfo(u){const q=(u||$('u').value).trim();if(!q)return;$('m').innerHTML='<span class=sp></span> جاري الجلب...';
if(shr){$('f').style.display='block';$('ti').textContent='جاري الجلب...';$('by').textContent='';$('op').innerHTML='';$('sg').innerHTML='';$('go').style.display='none';$('th').removeAttribute('src')}
try{const r=await api('/api/info',{url:q});$('m').textContent='';
if(r.kind=='list'){L=r;shr=0;document.body.classList.remove('sh');$('f').style.display='none';$('ls').style.display='block';$('lt').textContent=r.title+' ('+r.entries.length+')';
$('le').innerHTML=r.entries.map((e,i)=>`<div class=lr><input type=checkbox class=ck value=${i} checked><div class=tb><img loading=lazy src="${esc(e.thumb)}"><b>${tm(e.dur)}</b></div><span onclick="getInfo(L.entries[${i}].url)">${esc(e.title)}</span></div>`).join('');
$('lm').value=ST.mode||'v';$('lh').value=ST.h||'0'}
else{I=r;$('f').style.display='block';$('go').style.display='block';initV();scrollTo(0,0)}}
catch(e){$('m').textContent='خطأ: '+e;if(shr)closeSh()}}
function initV(){mode=ST.mode||'v';lg='';sb=[];emb=false;kd='m4a';const a=I.heights.filter(x=>I.ff||x.p);I.L=a.length?a:I.heights;
const q=+ST.h||0;hs=(I.L.find(x=>!q||x.h<=q)||I.L[0]||{}).h||0;
$('th').src=I.thumb||'';$('ti').textContent=I.title;$('by').textContent=I.by;$('du').textContent=tm(I.dur);draw()}
function row(t,it,on,k){return `<div class=rw><b>${t}</b><div class=cs>`+it.map(([v,n])=>`<span class="ch${on(v)?' on':''}" onclick='${k}=${JSON.stringify(v)};draw()'>${esc(n)}</span>`).join('')+`</div></div>`}
function draw(){$('sg').innerHTML=['v','a'].map(m=>`<span class="${mode==m?'on':''}" onclick="mode='${m}';draw()">${m=='v'?'🎬 فيديو + صوت':'🎧 صوت فقط'}</span>`).join('');let h='';
if(mode=='v')h+=row('الدقة',I.L.map(x=>[x.h,x.label+(x.size?' · '+mb(x.size):'')]),x=>hs==x,'hs');
else h+=row('الصيغة',[['m4a','M4A'+(I.ab?' · '+mb(I.ab):'')]].concat(I.ff?[['mp3','MP3']]:[]),x=>kd==x,'kd');
if(I.yt&&I.langs.length>1)h+=row('الدبلجة / لغة الصوت',[['','الأصلي']].concat(I.langs.map(x=>[x.code,ln(x.code)])),x=>lg==x,'lg');
if(mode=='v'){const s=I.subs.slice(0,6);if(I.auto)['ar','en'].forEach(c=>s.includes(c)||s.push(c));
if(s.length)h+=`<div class=rw><b>الترجمة</b><div class=cs>`+s.map(c=>`<span class="ch${sb.includes(c)?' on':''}" onclick="tg('${c}')">${ln(c)}</span>`).join('')+(I.ff&&sb.length?`<span class="ch${emb?' on':''}" onclick="emb=!emb;draw()">دمجها بالفيديو</span>`:'')+`</div></div>`}
$('op').innerHTML=h;const x=I.L.find(z=>z.h==hs);$('go').textContent='⬇ تحميل '+(mode=='v'?(x?x.label+(x.size?' · '+mb(x.size):''):''):'الصوت')}
function tg(c){sb=sb.includes(c)?sb.filter(x=>x!=c):sb.concat(c);draw()}
function go(){add([{url:I.url,title:I.title,thumb:I.thumb}],{mode,h:mode=='v'?hs:0,kind:kd,lang:lg,subs:mode=='v'?sb:[],embed:emb})}
function selAll(v){document.querySelectorAll('.ck').forEach(c=>c.checked=!!v)}
function dlSel(){const it=[...document.querySelectorAll('.ck')].filter(c=>c.checked).map(c=>L.entries[c.value]);if(!it.length)return toast('اختر عناصر');add(it,{mode:$('lm').value,h:$('lh').value,kind:'m4a'})}
async function add(items,opts){try{await api('/api/download',{items,opts});
if(shr){toast('بدأ التحميل ✅');shr=0;document.body.classList.remove('sh');$('f').style.display='none';location.hash='';if(ST.after!='stay')api('/api/hide').catch(()=>{});else tab(1)}
else{toast('أُضيف للتحميلات');$('f').style.display='none';tab(1)}}catch(e){toast('خطأ: '+e)}}
const bt=(t,p,id,f)=>`<button onclick="act('${p}','${id}',${f?1:0})">${t}</button>`;
function act(p,id,f){api('/api/'+p,{id,files:!!f}).then(poll)}
function render(js){const ids=new Set(js.map(j=>'j'+j.id));[...$('jl').children].forEach(c=>{if(!ids.has(c.id))c.remove()});$('em').style.display=js.length?'none':'block';
[...js].reverse().forEach(j=>{let c=$('j'+j.id);if(!c){c=document.createElement('div');c.id='j'+j.id;c.className='jc';
c.innerHTML='<div class=tb><img></div><div class=ji><b></b><small></small><div class=pb><i></i></div><div class=ac></div></div>';$('jl').prepend(c)}
const im=c.querySelector('img');if(j.thumb&&im.getAttribute('src')!=j.thumb)im.src=j.thumb;
c.querySelector('b').textContent=j.title;c.querySelector('i').style.width=j.pct+'%';
c.querySelector('small').textContent=(j.mode=='a'?'🎧 صوت':'🎬 '+(+j.q?j.q+'p':'فيديو'))+' · '+(S[j.status]||j.status)+(j.status=='done'?'':' '+j.pct+'%')+(j.speed?' · '+mb(j.speed)+'/s':'')+(j.eta?' · '+tm(j.eta):'')+(j.error?' · '+j.error:'');
if(c.dataset.s!=j.status){c.dataset.s=j.status;const run=['queued','downloading','processing'].includes(j.status);
c.querySelector('.ac').innerHTML=run?bt('⏸ إيقاف','cancel',j.id):(j.status=='done'?'':bt('▶ استئناف','resume',j.id))+bt('🗑 حذف','remove',j.id)+(j.status=='done'?bt('🗑 مع الملف','remove',j.id,1):'')}})}
async function poll(){clearTimeout(T);try{const r=await(await fetch('/api/jobs')).json();render(r.jobs);T=setTimeout(poll,r.jobs.some(j=>['queued','downloading','processing'].includes(j.status))?1000:4000)}catch(e){T=setTimeout(poll,4000)}}
function drawSet(){$('opts').innerHTML=OPT.map(([t,rows])=>`<div class=cd><h3>${t}</h3>`+rows.map(([k,l,os])=>`<div class=rw><b>${l}</b><div class=cs>`+os.map(([v,n])=>`<span class="ch${ST[k]===v?' on':''}" onclick='sv("${k}",${JSON.stringify(v)})'>${n}</span>`).join('')+'</div></div>').join('')+'</div>').join('')}
async function loadSet(){try{ST=await(await fetch('/api/settings')).json();$('dir').textContent=ST.dir;$('fr').textContent='المساحة الفارغة: '+mb(ST.free);
$('ver').textContent='yt-dlp '+ST.ver+' · ffmpeg: '+(ST.ff?'متوفر':'غير متوفر');$('up').textContent=ST.up||'';drawSet()}catch(e){}}
async function sv(k,v){ST[k]=v;drawSet();try{await api('/api/settings',{[k]:v})}catch(e){toast(e)}}
async function rf(){await sv('folder','');loadSet()}
async function cl(){try{const r=await api('/api/clean');toast('حُذف '+r.n+' ملف مؤقت')}catch(e){toast(e)}}
async function upd(){await api('/api/update');toast('جاري فحص التحديث...');setTimeout(loadSet,4000);setTimeout(loadSet,12000)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&cur==2)loadSet()});
function hashGo(){const h=decodeURIComponent(location.hash.slice(1));if(h.startsWith('share:')){shr=1;document.body.classList.add('sh');tab(0);$('u').value=h.slice(6);getInfo()}}
onhashchange=hashGo;loadSet().then(hashGo);poll();
</script></html>"""
