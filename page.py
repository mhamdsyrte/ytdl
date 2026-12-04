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
.hr{display:flex;align-items:center;gap:14px;background:var(--s1);border-radius:20px;padding:16px;margin:10px 0}
.hr i{width:44px;height:44px;border-radius:14px;background:var(--s2);display:grid;place-items:center;font-style:normal;font-size:22px}
.hr div{flex:1}.hr b{display:block}.hr>span{color:var(--mu);font-size:24px}
.sr{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:15px 4px;border-bottom:1px solid var(--s2)}
.sr:last-child{border:0}.sr span{color:var(--mu);font-size:14px;max-width:55%;word-break:break-all}
.rg{padding:14px 4px;border-bottom:1px solid var(--s2)}.rg .rl{display:flex;justify-content:space-between;margin-bottom:12px}.rg .rl span{color:var(--ac);font-weight:700}
input[type=range]{-webkit-appearance:none;width:100%;height:8px;border-radius:5px;background:var(--s3);outline:0}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:28px;height:28px;border-radius:50%;background:var(--g);box-shadow:0 2px 8px #0008}
.swt{width:52px;height:30px;border-radius:15px;background:var(--s3);position:relative;flex:none}
.swt:after{content:'';position:absolute;top:3px;right:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:.2s}
.swt.on{background:var(--ac)}.swt.on:after{right:25px}
#sht{position:fixed;left:0;right:0;bottom:0;background:var(--s1);border-radius:28px 28px 0 0;padding:18px;z-index:60;display:none;max-height:80vh;overflow:auto}
#bd2{display:none;position:fixed;inset:0;background:#000a;z-index:59}
.op{display:flex;align-items:center;gap:12px;padding:15px 6px;border-bottom:1px solid var(--s2);font-size:16px}
.op:last-child{border:0}.op u{width:22px;height:22px;border-radius:50%;border:2px solid var(--mu);flex:none}.op.on u{border:7px solid var(--ac)}
.st3{display:flex;gap:10px}.st3>div{flex:1;background:var(--s2);border-radius:16px;padding:12px;text-align:center}.st3 b{display:block;font-size:18px}
.bk{font-size:28px;padding:4px 12px;margin-left:6px;color:var(--mu)}
body.sh{background:transparent}.sh #home{display:none}.sh #bd{background:#0009}
.ji small{overflow-wrap:anywhere;word-break:break-word}body{overflow-x:hidden}
.jc{overflow:hidden}.ji small{overflow-wrap:anywhere;word-break:break-word}html,body{overflow-x:hidden}
</style>
<div id=bd onclick=closeSh()></div>
<div id=p0>
<h1 id=hero><i>⬇</i>محمّل الفيديو</h1>
<div class=cd><div class=in><input id=u placeholder="الصق رابطاً أو اكتب للبحث" autocomplete=off><button class="bt g" onclick=ps()>📋</button><button class=bt onclick=getInfo()>جلب</button></div><small id=m></small></div>
<div class=cd id=f style=display:none>
<span class=ch id=cx onclick=closeSh()>✕</span>
<div class=tb><img id=th referrerpolicy=no-referrer onerror="this.style.display='none'"><b id=du></b></div><div class=tt id=ti></div><small id=by></small>
<div class=sg id=sg></div><div id=op></div><button class="bt w" id=go onclick=go()></button></div>
<div class=cd id=ls style=display:none><b id=lt></b><br><small>اضغط العنوان لفتح خياراته، أو حدّد وحمّل دفعة واحدة</small><div id=le></div>
<div class=cs style=margin-top:10px><span class=ch onclick=selAll(1)>الكل</span><span class=ch onclick=selAll(0)>لا شيء</span></div>
<select id=lm><option value=v>🎬 فيديو + صوت</option><option value=a>🎧 صوت فقط</option></select>
<select id=lh><option value=0>أعلى جودة</option><option value=1080>1080p</option><option value=720>720p</option><option value=480>480p</option><option value=360>360p</option></select>
<button class="bt w" onclick=dlSel()>⬇ تحميل المحدد</button></div>
<div id=home><div class=cd><div class=st3 id=st3></div></div>
<div class=cd id=hist style=display:none><h3>🔎 بحثك الأخير</h3><div class=cs id=hc></div></div>
<div class=cd id=rec style=display:none><h3>📥 آخر التحميلات</h3><div id=rl></div></div>
<div class=cd><h3>🌐 مواقع مدعومة</h3><div class=cs><span class=ch>YouTube</span><span class=ch>Instagram</span><span class=ch>TikTok</span><span class=ch>Facebook</span><span class=ch>X</span><span class=ch>Vimeo</span><span class=ch>SoundCloud</span><span class=ch>Reddit</span></div><small style=display:block;margin-top:10px>وأكثر من ألف موقع آخر</small></div></div>
</div>
<div id=p1 style=display:none><h1><i>📥</i>التحميلات</h1>
<div class=cs><span class=ch onclick="api('/api/resumeall').then(poll)">▶ استئناف الكل</span><span class=ch onclick="api('/api/clear').then(poll)">🧹 مسح المنتهي</span></div>
<div id=jl></div><div id=em class=cd style=text-align:center><small>لا توجد تحميلات بعد</small></div></div>
<div id=p2 style=display:none><div id=hub></div><div id=sub style=display:none></div></div>
<div id=bd2 onclick=shut()></div><div id=sht></div>
<div id=t></div>
<nav><button id=n0 class=on onclick=tab(0)><span>⬇️</span>تحميل</button><button id=n1 onclick=tab(1)><span>📥</span>التحميلات</button><button id=n2 onclick=tab(2)><span>⚙️</span>الإعدادات</button></nav>
<script>
const $=x=>document.getElementById(x);let I,L,T,ST={},cur=0,mode='v',hs=0,lg='',kd='m4a',sb=[],emb=false,sp=false,shr=0;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const mb=n=>n>=1073741824?(n/1073741824).toFixed(1)+'GB':n>=1048576?(n/1048576).toFixed(1)+'MB':n>=1024?(n/1024).toFixed(0)+'KB':n?Math.round(n)+'B':'';
const tm=n=>{n=Math.floor(n||0);const h=Math.floor(n/3600),m=Math.floor(n%3600/60),s=n%60,p=x=>String(x).padStart(2,'0');return(h?h+':'+p(m):m)+':'+p(s)};
const LN={ar:'العربية',en:'English',fr:'Français',es:'Español',de:'Deutsch',ru:'Русский',tr:'Türkçe',hi:'हिन्दी',ja:'日本語',ko:'한국어',pt:'Português',it:'Italiano',id:'Indonesia',zh:'中文',ur:'اردو',fa:'فارسی'};
const ln=c=>LN[c.split('-')[0]]||c;
const S={queued:'بالانتظار',downloading:'يحمّل',processing:'معالجة',done:'تم ✅',paused:'متوقف',error:'فشل'};
const er=e=>/not available/.test(e)?'هذه الدقة غير متاحة لهذا الفيديو، جرّب دقة أخرى':/ffmpeg/i.test(e)?'يحتاج ffmpeg':e.split(' @ ')[0].slice(0,120);
const mq=u=>u?u.replace('hqdefault','mqdefault'):'';
let pgk='',JB=[],HH=[];
const PG=[{k:'st',i:'📁',t:'التخزين',r:[{k:'dir',t:'مجلد الحفظ',x:'f'},{k:'subdir',t:'تنظيم الملفات',x:'c',o:[['none','بدون تنظيم'],['type','مجلد للفيديو وآخر للصوت'],['uploader','مجلد لكل قناة']]},{k:'minfree',t:'أقل مساحة حرة',x:'s',v:[0,256,512,1024,2048,5120,10240],f:v=>v?mb(v*1048576):'بلا حد'},{k:'clean',t:'حذف الملفات المؤقتة',x:'b'},{k:'storage',t:'صلاحية كل الملفات',x:'b'}]},
{k:'dl',i:'⬇️',t:'التحميل',r:[{k:'mode',t:'النوع الافتراضي',x:'c',o:[['v','فيديو + صوت'],['a','صوت فقط']]},{k:'h',t:'الجودة الافتراضية',x:'c',o:[['0','الأعلى المتاحة'],['1080','1080p'],['720','720p'],['480','480p'],['360','360p']]},{k:'container',t:'صيغة الفيديو',x:'c',o:[['mkv','MKV'],['mp4','MP4']]},{k:'parallel',t:'تحميلات متزامنة',x:'s',v:[1,2,3,4,5],f:v=>v},{k:'after',t:'بعد البدء من المشاركة',x:'c',o:[['hide','العودة للتطبيق السابق'],['stay','البقاء في التطبيق']]}]},
{k:'nw',i:'📶',t:'الشبكة',r:[{k:'wifi',t:'Wi-Fi فقط',x:'t'},{k:'limit',t:'حد السرعة',x:'s',v:[0,256,512,1024,2048,4096,8192,16384],f:v=>v?mb(v*1024)+'/ث':'بلا حد'},{k:'frag',t:'اتصالات متوازية',x:'s',v:[1,2,4,6,8,12,16],f:v=>v},{k:'retries',t:'إعادة المحاولة',x:'s',v:[0,3,5,10,15,20,30],f:v=>v},{k:'timeout',t:'مهلة الاتصال',x:'s',v:[10,15,20,30,45,60,90,120],f:v=>v+' ث'}]},
{k:'up',i:'🔄',t:'التحديث',r:[{k:'autoupd',t:'فحص تحديث yt-dlp',x:'c',o:[['off','متوقف'],['launch','عند كل تشغيل'],['daily','يومياً'],['weekly','أسبوعياً']]},{k:'ver',t:'الإصدار الحالي',x:'i'},{k:'chk',t:'تحقق الآن',x:'b'}]}];
const RW=k=>PG.flatMap(p=>p.r).find(a=>a.k==k);
function toast(t){const e=$('t');e.textContent=t;e.style.display='block';clearTimeout(e.k);e.k=setTimeout(()=>e.style.display='none',3000)}
async function api(p,d){const r=await fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d||{})});const j=await r.json();if(j.error)throw j.error;return j}
function tab(n){cur=n;for(let i=0;i<3;i++){$('p'+i).style.display=i==n?'block':'none';$('n'+i).className=i==n?'on':''}if(n==2)loadSet();if(n==1)poll()}
window.onBack=()=>{if($('sht').style.display=='block'){shut();return true}if(shr){closeSh();return true}if(cur==2&&pgk){bkp();return true}if(cur){tab(0);return true}return false};
function closeSh(){shr=0;document.body.classList.remove('sh');$('f').style.display='none';location.hash='';api('/api/hide').catch(()=>{})}
async function getInfo(u){const q=(u||$('u').value).trim();if(!q)return;$('m').innerHTML='<span class=sp></span> جاري الجلب...';
if(shr){$('f').style.display='block';$('ti').textContent='جاري الجلب...';$('by').textContent='';$('op').innerHTML='';$('sg').innerHTML='';$('go').style.display='none';$('th').removeAttribute('src')}
try{const r=await api('/api/info',{url:q});$('m').textContent='';addH(q,r.title);
if(r.kind=='list'){L=r;shr=0;document.body.classList.remove('sh');$('f').style.display='none';$('ls').style.display='block';$('lt').textContent=r.title+' ('+r.entries.length+')';
$('le').innerHTML=r.entries.map((e,i)=>`<div class=lr><input type=checkbox class=ck value=${i} checked><div class=tb><img referrerpolicy=no-referrer loading=lazy src="${esc(mq(e.thumb))}" onerror="this.style.display='none'"><b>${tm(e.dur)}</b></div><span onclick="getInfo(L.entries[${i}].url)">${esc(e.title)}</span></div>`).join('');
$('lm').value=ST.mode||'v';$('lh').value=ST.h||'0'}
else{I=r;$('f').style.display='block';$('go').style.display='block';initV();scrollTo(0,0)}}
catch(e){$('m').textContent='خطأ: '+e;if(shr)closeSh()}}
function initV(){mode=ST.mode||'v';lg='';sb=[];emb=false;kd='m4a';sp=!I.ff&&!I.heights.some(x=>x.p||(I.mux&&x.m));fixL();
const q=+ST.h||0;hs=(I.L.find(x=>!q||x.h<=q)||I.L[0]||{}).h||0;
$('th').style.display='';$('th').src=mq(I.thumb);$('ti').textContent=I.title;$('by').textContent=I.by;$('du').textContent=tm(I.dur);draw()}
function row(t,it,on,k){return `<div class=rw><b>${t}</b><div class=cs>`+it.map(([v,n])=>`<span class="ch${on(v)?' on':''}" onclick='${k}=${JSON.stringify(v)};draw()'>${esc(n)}</span>`).join('')+`</div></div>`}
function fixL(){I.L=(I.ff||sp)?I.heights:I.heights.filter(x=>x.p||(I.mux&&x.m));if(!I.L.find(x=>x.h==hs))hs=(I.L[0]||{}).h||0}
function draw(){fixL();$('sg').innerHTML=['v','a'].map(m=>`<span class="${mode==m?'on':''}" onclick="mode='${m}';draw()">${m=='v'?'🎬 فيديو + صوت':'🎧 صوت فقط'}</span>`).join('');let h='';
if(mode=='v'&&!I.ff&&I.heights.some(x=>x.p||(I.mux&&x.m)))h+=row('طريقة الحفظ',[[false,'ملف واحد (دمج تلقائي)'],[true,'ملفان منفصلان']],x=>sp==x,'sp');
if(mode=='v'&&!I.ff&&!I.heights.some(x=>x.p||(I.mux&&x.m)))h+='<small>هذا الفيديو لا يوفر ملفاً جاهزاً للدمج، فسيُحفظ الفيديو والصوت كملفين منفصلين.</small>';
if(mode=='v')h+=row('الدقة',I.L.map(x=>[x.h,x.label+(x.size?' · '+mb(x.size):'')]),x=>hs==x,'hs');
else h+=row('الصيغة',[['m4a','M4A'+(I.ab?' · '+mb(I.ab):'')]].concat(I.ff?[['mp3','MP3']]:[]),x=>kd==x,'kd');
if(I.yt&&I.langs.length>1)h+=row('الدبلجة / لغة الصوت',[['','الأصلي']].concat(I.langs.map(x=>[x.code,ln(x.code)])),x=>lg==x,'lg');
if(mode=='v'){const s=I.subs.slice(0,6);if(I.auto)['ar','en'].forEach(c=>s.includes(c)||s.push(c));
if(s.length)h+=`<div class=rw><b>الترجمة</b><div class=cs>`+s.map(c=>`<span class="ch${sb.includes(c)?' on':''}" onclick="tg('${c}')">${ln(c)}</span>`).join('')+(I.ff&&sb.length?`<span class="ch${emb?' on':''}" onclick="emb=!emb;draw()">دمجها بالفيديو</span>`:'')+`</div></div>`}
$('op').innerHTML=h;const x=I.L.find(z=>z.h==hs);$('go').textContent='⬇ تحميل '+(mode=='v'?(x?x.label+(x.size?' · '+mb(x.size):''):''):'الصوت')}
function tg(c){sb=sb.includes(c)?sb.filter(x=>x!=c):sb.concat(c);draw()}
function go(){add([{url:I.url,title:I.title,thumb:I.thumb}],{mode,h:mode=='v'?hs:0,lab:(I.L.find(z=>z.h==hs)||{}).label||'',kind:kd,lang:lg,subs:mode=='v'?sb:[],embed:emb,sep:sp&&!I.ff})}
function selAll(v){document.querySelectorAll('.ck').forEach(c=>c.checked=!!v)}
function dlSel(){const it=[...document.querySelectorAll('.ck')].filter(c=>c.checked).map(c=>L.entries[c.value]);if(!it.length)return toast('اختر عناصر');add(it,{mode:$('lm').value,h:$('lh').value,kind:'m4a'})}
async function add(items,opts){try{await api('/api/download',{items,opts});
if(shr){toast('بدأ التحميل ✅');shr=0;document.body.classList.remove('sh');$('f').style.display='none';location.hash='';if(ST.after!='stay')api('/api/hide').catch(()=>{});else tab(1)}
else{toast('أُضيف للتحميلات');$('f').style.display='none';tab(1)}}catch(e){toast('خطأ: '+e)}}
const bt=(t,p,id,f)=>`<button onclick="act('${p}','${id}',${f?1:0})">${t}</button>`;
function act(p,id,f){api('/api/'+p,{id,files:!!f}).then(poll)}
function render(js){home(js);const ids=new Set(js.map(j=>'j'+j.id));[...$('jl').children].forEach(c=>{if(!ids.has(c.id))c.remove()});$('em').style.display=js.length?'none':'block';
[...js].reverse().forEach(j=>{let c=$('j'+j.id);if(!c){c=document.createElement('div');c.id='j'+j.id;c.className='jc';
c.innerHTML='<div class=tb><img referrerpolicy=no-referrer onerror="this.style.display=\'none\'"></div><div class=ji><b></b><small></small><div class=pb><i></i></div><div class=ac></div></div>';$('jl').prepend(c)}
const im=c.querySelector('img');if(j.thumb&&im.getAttribute('src')!=mq(j.thumb)){im.style.display='';im.src=mq(j.thumb)}
c.querySelector('b').textContent=j.title;c.querySelector('i').style.width=j.pct+'%';
c.querySelector('small').textContent=(j.mode=='a'?'🎧 صوت':'🎬 '+(j.q&&j.q!='0'?(String(j.q).includes('p')?j.q:j.q+'p'):'فيديو'))+' · '+(S[j.status]||j.status)+(j.status=='done'?'':' '+j.pct+'%')+(j.speed?' · '+mb(j.speed)+'/s':'')+(j.eta?' · '+tm(j.eta):'')+(j.error?' · '+er(j.error):'');
if(c.dataset.s!=j.status){c.dataset.s=j.status;const run=['queued','downloading','processing'].includes(j.status);
c.querySelector('.ac').innerHTML=run?bt('⏸ إيقاف','cancel',j.id):(j.status=='done'?'':bt('▶ استئناف','resume',j.id))+bt('🗑 حذف','remove',j.id)+(j.status=='done'?bt('🗑 مع الملف','remove',j.id,1):'')}})}
async function poll(){clearTimeout(T);try{const r=await(await fetch('/api/jobs')).json();render(r.jobs);T=setTimeout(poll,r.jobs.some(j=>['queued','downloading','processing'].includes(j.status))?1000:4000)}catch(e){T=setTimeout(poll,4000)}}
const vt=r=>{const v=ST[r.k];if(r.x=='c'){const o=r.o.find(a=>String(a[0])==String(v));return o?o[1]:''}if(r.x=='s')return r.f(+v);if(r.x=='f')return ST.dir||'';if(r.k=='storage')return 'لحفظ أسرع ومباشر في مجلد التنزيلات';if(r.x=='i')return 'yt-dlp '+(ST.ver||'')+' · ffmpeg '+(ST.ff?'✓':'✗');return ''};
function drawSet(){if(!pgk){$('hub').style.display='block';$('sub').style.display='none';
$('hub').innerHTML='<h1><i>⚙️</i>الإعدادات</h1>'+PG.map(p=>`<div class=hr onclick="op('${p.k}')"><i>${p.i}</i><div><b>${p.t}</b><small>${p.r.filter(r=>'cst'.includes(r.x)).map(r=>r.t).slice(0,3).join(' · ')}</small></div><span>‹</span></div>`).join('');return}
const p=PG.find(a=>a.k==pgk);$('hub').style.display='none';$('sub').style.display='block';
$('sub').innerHTML=`<div style="display:flex;align-items:center;margin-bottom:6px"><span class=bk onclick=bkp()>→</span><h1 style=margin:0><i>${p.i}</i>${p.t}</h1></div><div class=cd>`+p.r.map(r=>{
if(r.x=='s'){const ix=r.v.findIndex(a=>a>=+ST[r.k]),i=ix<0?r.v.length-1:ix;return `<div class=rg><div class=rl><b>${r.t}</b><span id="s_${r.k}">${r.f(r.v[i])}</span></div><input type=range min=0 max=${r.v.length-1} value=${i} oninput="slv('${r.k}',this.value)" onchange="slc('${r.k}',this.value)"></div>`}
if(r.x=='t')return `<div class=sr onclick="sv('${r.k}',!ST['${r.k}'])"><b>${r.t}</b><div class="swt${ST[r.k]?' on':''}"></div></div>`;
const a=r.x=='c'?`sheet('${r.k}')`:r.k=='dir'?`api('/api/pick')`:r.k=='clean'?'cl()':r.k=='chk'?'upd()':r.k=='storage'?'askStorage()':'0';
return `<div class=sr onclick="${a}"><b>${r.t}</b><span>${esc(vt(r))}</span></div>`}).join('')+'</div>'+(p.k=='up'&&ST.up?`<small>${esc(ST.up)}</small>`:'')}
function op(k){pgk=k;drawSet();scrollTo(0,0)}function bkp(){pgk='';drawSet()}
function sheet(k){const r=RW(k);$('sht').innerHTML=`<h3>${r.t}</h3>`+r.o.map(([v,n])=>`<div class="op${String(ST[k])==String(v)?' on':''}" onclick='sv("${k}",${JSON.stringify(v)});shut()'><u></u>${esc(n)}</div>`).join('');$('sht').style.display=$('bd2').style.display='block'}
function shut(){$('sht').style.display=$('bd2').style.display='none'}
function slv(k,i){const r=RW(k);$('s_'+k).textContent=r.f(r.v[i])}
function slc(k,i){sv(k,RW(k).v[i])}
async function sv(k,v){ST[k]=v;drawSet();try{await api('/api/settings',{[k]:v})}catch(e){toast(e)}}
async function loadSet(){try{ST=await(await fetch('/api/settings')).json();drawSet();home()}catch(e){}}
async function cl(){try{const r=await api('/api/clean');toast('حُذف '+r.n+' ملف مؤقت')}catch(e){toast(e)}}
function askStorage(){$('sht').innerHTML=`<h3>صلاحية الوصول لكل الملفات</h3><p style="color:var(--mu);line-height:1.6">يحتاجها التطبيق فقط ليحفظ ما تحمّله مباشرة في مجلد التنزيلات على جهازك، ولا يصل لأي شيء آخر غيره. يمكنك رفضها والاستمرار بدونها.</p><div class=cs style="margin-top:12px"><button class=bt onclick="api('/api/storage');shut()">متابعة</button><button class="bt g" onclick=shut()>لاحقاً</button></div>`;$('sht').style.display=$('bd2').style.display='block'}
async function upd(){await api('/api/update');toast('جاري فحص التحديث...');setTimeout(loadSet,4000);setTimeout(loadSet,12000)}
function home(js){if(js)JB=js;const a=JB.filter(j=>['queued','downloading','processing'].includes(j.status)).length,d=JB.filter(j=>j.status=='done').length;
$('st3').innerHTML=`<div><b>${a}</b><small>جارية</small></div><div><b>${d}</b><small>مكتملة</small></div><div><b>${ST.free?mb(ST.free):'—'}</b><small>مساحة حرة</small></div>`;
let h=[];try{h=JSON.parse(localStorage.h||'[]')}catch(e){}HH=h;$('hist').style.display=h.length?'block':'none';$('hc').innerHTML=h.map((x,i)=>`<span class=ch onclick="getInfo(HH[${i}].q)">${esc(x.l)}</span>`).join('');
const r=[...JB].sort((x,y)=>y.t-x.t).slice(0,3);$('rec').style.display=r.length?'block':'none';
$('rl').innerHTML=r.map(j=>`<div class=lr onclick="tab(1)"><div class=tb><img referrerpolicy=no-referrer src="${esc(mq(j.thumb))}" onerror="this.style.display='none'"></div><span>${esc(j.title)}<br><small>${S[j.status]||''}</small></span></div>`).join('')}
function addH(q,l){try{const h=JSON.parse(localStorage.h||'[]').filter(x=>x.q!=q);h.unshift({q,l:(l||q).slice(0,28)});localStorage.h=JSON.stringify(h.slice(0,8))}catch(e){}home()}
async function ps(){try{const t=await navigator.clipboard.readText();if(t){$('u').value=t;getInfo()}else toast('الحافظة فارغة')}catch(e){toast('الصق الرابط يدوياً في الخانة')}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&cur==2)loadSet()});
function hashGo(){const h=decodeURIComponent(location.hash.slice(1));if(h.startsWith('share:')){shr=1;document.body.classList.add('sh');tab(0);$('u').value=h.slice(6);getInfo()}}
onhashchange=hashGo;loadSet().then(hashGo);poll();
</script></html>"""
