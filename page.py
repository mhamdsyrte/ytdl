# -*- coding: utf-8 -*-
PAGE = r"""<!doctype html><html lang=ar dir=rtl><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>محمّل يوتيوب</title>
<style>
*{box-sizing:border-box}body{font-family:sans-serif;background:#0f1115;color:#e8e8e8;margin:auto;padding:10px 10px 70px;max-width:640px}
.c{background:#1a1d24;border-radius:12px;padding:12px;margin:10px 0}
input,select,button{width:100%;padding:11px;margin:5px 0;border-radius:8px;border:1px solid #333;background:#232733;color:#fff;font-size:15px}
button{background:#e53935;border:0;font-weight:bold}button.s{background:#444;width:auto;padding:6px 12px;margin:6px 0 0 6px}
input[type=checkbox]{width:auto;margin:0 0 0 8px}img{width:100%;border-radius:8px}
.r{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid #2a2d36}.r img{width:80px;flex:none}.r span{flex:1;font-size:14px}
.b{height:8px;background:#333;border-radius:4px;overflow:hidden;margin:8px 0}.b i{display:block;height:100%;background:#4caf50}
small{color:#9aa}label{display:block;margin-top:6px}
nav{position:fixed;bottom:0;left:0;right:0;display:flex;background:#1a1d24}nav button{background:0;border-radius:0;margin:0}nav .on{color:#e53935}
#t{position:fixed;bottom:60px;left:10px;right:10px;background:#444;padding:10px;border-radius:8px;display:none;text-align:center}
</style>
<div id=p0>
<div class=c><input id=u placeholder="الصق رابطاً (فيديو/قائمة تشغيل) أو اكتب كلمات للبحث"><button onclick=getInfo()>جلب / بحث</button><small id=m></small></div>
<div class=c id=f style=display:none>
<img id=th><b id=ti></b><br><small id=du></small>
<label>النوع</label><select id=mode onchange=sw()><option value=v>فيديو</option><option value=a>صوت فقط</option></select>
<div id=vb><label>الجودة</label><select id=h></select>
<label><input type=checkbox id=e>دمج الترجمة داخل الفيديو</label></div>
<div id=ab style=display:none><label>صيغة الصوت</label><select id=kind></select></div>
<div id=lb style=display:none><label>لغة الصوت / الدبلجة</label><select id=lang></select></div>
<label>الترجمات (مثل ar,en)</label><input id=sub placeholder="اتركه فارغاً بدون ترجمة"><small id=sh></small>
<button onclick=go()>بدء التحميل</button></div>
<div class=c id=ls style=display:none><b id=lt></b><br><small>اضغط على العنوان لفتح خياراته، أو حدّد وحمّل دفعة واحدة</small>
<div id=le></div>
<button class=s onclick=selAll(1)>الكل</button><button class=s onclick=selAll(0)>لا شيء</button>
<select id=lm><option value=v>فيديو</option><option value=a>صوت</option></select>
<select id=lh><option value=0>أعلى جودة</option><option value=1080>1080p</option><option value=720>720p</option><option value=480>480p</option><option value=360>360p</option></select>
<button onclick=dlSel()>تحميل المحدد</button></div>
</div>
<div id=p1 style=display:none><button class=s onclick="api('/api/resumeall').then(poll)">استئناف الكل</button><button class=s onclick="api('/api/clear').then(poll)">مسح المنتهي</button><div id=jl></div></div>
<div id=p2 style=display:none><div class=c>
<label>مجلد الحفظ (فارغ = تلقائي)</label><input id=sf>
<label>تحميلات متزامنة (1-5)</label><input id=sp type=number min=1 max=5>
<label>حد السرعة KB/s (0 = بلا حد)</label><input id=sl type=number min=0>
<label><input type=checkbox id=sm>حفظ الفيديو بصيغة mp4 بدل mkv</label>
<button onclick=saveSet()>حفظ</button><button class=s onclick=upd()>تحديث yt-dlp</button><br><small id=si></small></div></div>
<div id=t></div>
<nav><button id=n0 class=on onclick=tab(0)>⬇️ تحميل</button><button id=n1 onclick=tab(1)>📋 التحميلات</button><button id=n2 onclick=tab(2)>⚙️ إعدادات</button></nav>
<script>
const $=x=>document.getElementById(x);let I,L,T,cur=0;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const mb=n=>n>=1048576?(n/1048576).toFixed(1)+'MB':n>=1024?(n/1024).toFixed(0)+'KB':n?Math.round(n)+'B':'';
const tm=n=>{n=Math.floor(n||0);const h=Math.floor(n/3600),m=Math.floor(n%3600/60),s=n%60,p=x=>String(x).padStart(2,'0');return(h?h+':'+p(m):m)+':'+p(s)};
const S={queued:'بالانتظار',downloading:'يحمّل',processing:'معالجة/دمج',done:'تم ✅',paused:'متوقف',error:'فشل'};
function toast(t){const e=$('t');e.textContent=t;e.style.display='block';setTimeout(()=>e.style.display='none',3000)}
async function api(p,d){const r=await fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d||{})});const j=await r.json();if(j.error)throw j.error;return j}
function tab(n){cur=n;for(let i=0;i<3;i++){$('p'+i).style.display=i==n?'block':'none';$('n'+i).className=i==n?'on':''}if(n==2)loadSet();if(n==1)poll()}
window.onBack=()=>{if(cur){tab(0);return true}return false};
async function getInfo(u){const q=(u||$('u').value).trim();if(!q)return;$('m').textContent='جاري الجلب...';
try{const r=await api('/api/info',{url:q});$('m').textContent='';
if(r.kind=='list'){L=r;$('f').style.display='none';$('ls').style.display='block';$('lt').textContent=r.title+' ('+r.entries.length+')';
$('le').innerHTML=r.entries.map((e,i)=>`<div class=r><input type=checkbox class=ck value=${i} checked><img src="${esc(e.thumb)}"><span onclick="getInfo(L.entries[${i}].url)">${esc(e.title)}<br><small>${tm(e.dur)}</small></span></div>`).join('')}
else{I=r;$('f').style.display='block';showVideo();window.scrollTo(0,0)}}catch(e){$('m').textContent='خطأ: '+e}}
function showVideo(){$('th').src=I.thumb||'';$('ti').textContent=I.title;$('du').textContent=tm(I.dur)+(I.by?' · '+I.by:'');
const a=I.heights.filter(x=>I.ff||x.p);$('h').innerHTML=(a.length?a:I.heights).map(x=>`<option value=${x.h}>${x.h}p ${x.size?'(~'+mb(x.size)+')':''}</option>`).join('');
$('lang').innerHTML='<option value="">الأصلي</option>'+I.langs.map(l=>`<option value="${l.code}">${l.code} ${esc(l.note)}</option>`).join('');
$('lb').style.display=I.langs.length>1?'block':'none';
$('sh').textContent='يدوية: '+(I.subs.join(', ')||'لا يوجد')+' | تلقائية: '+I.auto+' لغة';
$('kind').innerHTML='<option value=m4a>m4a</option>'+(I.ff?'<option value=mp3>mp3</option>':'');
$('m').textContent=I.ff?'':'بدون ffmpeg: تظهر الجودات الجاهزة (فيديو+صوت) فقط ولا يوجد دمج/mp3'}
function sw(){const v=$('mode').value=='v';$('vb').style.display=v?'block':'none';$('ab').style.display=v?'none':'block'}
function selAll(v){document.querySelectorAll('.ck').forEach(c=>c.checked=!!v)}
async function add(items,opts){try{await api('/api/download',{items,opts});toast('أُضيف للتحميلات: '+items.length);tab(1)}catch(e){toast('خطأ: '+e)}}
function go(){add([{url:I.url,title:I.title}],{mode:$('mode').value,h:$('h').value,kind:$('kind').value,lang:$('lang').value,
subs:$('sub').value.split(',').map(s=>s.trim()).filter(Boolean),embed:$('e').checked})}
function dlSel(){const it=[...document.querySelectorAll('.ck')].filter(c=>c.checked).map(c=>L.entries[c.value]);
if(!it.length)return toast('اختر عناصر');add(it,{mode:$('lm').value,h:$('lh').value,kind:'m4a'})}
const bt=(t,p,id,f)=>`<button class=s onclick="act('${p}','${id}',${f?1:0})">${t}</button>`;
function act(p,id,f){api('/api/'+p,{id,files:!!f}).then(poll)}
function render(js){const ids=new Set(js.map(j=>'j'+j.id));[...$('jl').children].forEach(c=>{if(!ids.has(c.id))c.remove()});
[...js].reverse().forEach(j=>{let c=$('j'+j.id);if(!c){c=document.createElement('div');c.id='j'+j.id;c.className='c';
c.innerHTML='<b></b><div class=b><i></i></div><small></small><br><span></span>';$('jl').prepend(c)}
c.querySelector('b').textContent=j.title;c.querySelector('i').style.width=j.pct+'%';
c.querySelector('small').textContent=(S[j.status]||j.status)+' '+j.pct+'%'+(j.speed?' · '+mb(j.speed)+'/s':'')+(j.eta?' · '+tm(j.eta):'')+(j.error?' '+j.error:'');
if(c.dataset.s!=j.status){c.dataset.s=j.status;const run=['queued','downloading','processing'].includes(j.status);
c.querySelector('span').innerHTML=run?bt('إيقاف','cancel',j.id):(j.status=='done'?'':bt('استئناف','resume',j.id))+bt('حذف','remove',j.id)+(j.status=='done'?bt('حذف مع الملف','remove',j.id,1):'')}})}
async function poll(){clearTimeout(T);try{const r=await(await fetch('/api/jobs')).json();render(r.jobs);
T=setTimeout(poll,r.jobs.some(j=>['queued','downloading','processing'].includes(j.status))?1000:4000)}catch(e){T=setTimeout(poll,4000)}}
async function loadSet(){const s=await(await fetch('/api/settings')).json();$('sf').value=s.folder;$('sp').value=s.parallel;$('sl').value=s.limit;$('sm').checked=s.mp4;
$('si').textContent='المجلد: '+s.dir+' | ffmpeg: '+(s.ff?'نعم':'لا')+' | yt-dlp: '+s.ver+(s.up?' | '+s.up:'')}
async function saveSet(){try{await api('/api/settings',{folder:$('sf').value,parallel:$('sp').value,limit:$('sl').value,mp4:$('sm').checked});toast('تم الحفظ');loadSet()}catch(e){toast(e)}}
async function upd(){await api('/api/update');toast('جاري تحديث yt-dlp...');setTimeout(loadSet,6000)}
function hashGo(){if(location.hash.length>1){$('u').value=decodeURIComponent(location.hash.slice(1));tab(0);getInfo()}}
onhashchange=hashGo;hashGo();poll();
</script></html>"""
