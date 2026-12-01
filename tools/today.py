"""The PizarraPad Today screen (/today/): clock, Now/Next schedule, quick tools, My classes, backup.
Everything is saved only in this browser. No ads on this page (it lives on the projector)."""

TODAY = r'''<div class="tool td" id="td"><button class="fs" type="button" onclick="const t=this.parentElement;if(document.fullscreenElement)document.exitFullscreen();else if(t.requestFullscreen)t.requestFullscreen();else if(t.webkitRequestFullscreen)t.webkitRequestFullscreen()">⛶ Full screen</button>
 <div class="td-top"><div class="td-clock" id="tdClock">--:--</div><div class="td-date" id="tdDate"></div></div>
 <div class="td-now" id="tdNow"></div>
 <div class="td-bar"><i id="tdBar"></i></div>
 <div class="td-next" id="tdNext"></div>
 <div class="td-agenda" id="tdAgenda"></div>
</div>

<div class="td-cols">
 <section class="td-card"><h2>Today’s schedule</h2>
  <p class="muted small">Add the start time of each part of your day. The big screen shows what’s happening now, how long is left, and what’s next.</p>
  <div id="tdRows"></div>
  <div class="td-btns"><button type="button" id="tdAdd">+ Add a row</button><label class="small"><input type="checkbox" id="tdWeek"> A different schedule for each weekday</label></div>
 </section>
 <section class="td-card"><h2>Start a tool</h2>
  <div class="td-quick" id="tdQuick"></div>
 </section>
</div>

<section class="td-card" id="classes"><h2>👥 My classes</h2>
 <p class="muted small">Save each class list once. It’s ready in the name picker, spinner wheel and animal race, so you never retype names.</p>
 <div id="tdClasses"></div>
 <details class="td-new" id="tdNewBox"><summary id="tdNewSum">+ Add a class</summary>
  <input type="text" id="tdCName" maxlength="40" placeholder="Class name, e.g. Grade 5 Rizal or Period 3">
  <textarea id="tdCNames" placeholder="Paste or type the students’ names, one per line"></textarea>
  <div class="td-btns"><button type="button" class="pri" id="tdCSave">Save class</button><button type="button" id="tdCCancel">Cancel</button><span class="small muted" id="tdCInfo"></span></div>
 </details>
</section>

<section class="td-card" id="backup"><h2>💾 Backup</h2>
 <p class="muted small">Your schedule, classes, boards and tool settings are saved in this browser only. Download a backup to move them to another computer or keep them safe.</p>
 <div class="td-btns"><button type="button" id="tdBackup">⬇ Download backup</button><label class="btnlike">⬆ Restore from a backup file<input type="file" id="tdRestore" accept=".json,application/json" hidden></label><span class="small muted" id="tdBInfo"></span></div>
</section>

<style>
.td{padding-top:60px;text-align:center}
.td-top{display:flex;flex-direction:column;align-items:center}
.td-clock{font-family:var(--display);font-size:clamp(64px,13vw,160px);line-height:1}
.td-date{font-size:clamp(18px,2.6vw,28px);opacity:.85;margin-top:6px}
.td-now{font-size:clamp(24px,4vw,48px);font-weight:700;margin:22px 0 6px;min-height:1.2em}
.td-now small{display:block;font-size:.5em;font-weight:600;opacity:.8;margin-top:4px}
.td-bar{height:10px;border-radius:9px;background:rgba(242,240,228,.18);max-width:620px;margin:10px auto 14px;overflow:hidden}
.td-bar i{display:block;height:100%;width:0;background:var(--chalk);border-radius:9px;transition:width .5s}
.td-next{font-size:clamp(16px,2.2vw,24px);opacity:.85}
.td-agenda{display:none;margin:22px auto 0;max-width:640px;text-align:left}
.td:fullscreen .td-agenda{display:block;columns:2;column-gap:28px;max-width:1100px;width:100%}.td:fullscreen .td-agenda div{break-inside:avoid}
.td:fullscreen .td-bar{width:100%}
.td:fullscreen>*{flex-shrink:0}
.td:fullscreen .td-clock{font-size:clamp(56px,11vh,140px)}
.td:fullscreen .td-now{margin-top:2vh}
.td-agenda div{display:flex;gap:16px;padding:6px 10px;border-radius:10px;font-size:clamp(16px,2vw,24px);opacity:.6}
.td-agenda div.on{opacity:1;background:rgba(242,240,228,.14);font-weight:700}
.td-agenda b{min-width:5.2em;font-variant-numeric:tabular-nums}
.td-cols{display:grid;grid-template-columns:1.2fr 1fr;gap:18px}
@media(max-width:820px){.td-cols{grid-template-columns:minmax(0,1fr)}}
.td-cols>*{min-width:0}
.td-card{border:1px solid var(--line);border-radius:16px;padding:18px;margin:0 0 18px;background:var(--card)}
.td-card h2{margin:0 0 6px;font-size:22px}
.td-card .small{font-size:14px}
.td-row{display:flex;gap:8px;align-items:center;margin:6px 0}
.td-row input[type=time]{width:8.8em;flex:none;padding-left:6px;padding-right:4px}
.td-row input[type=text]{flex:1;min-width:0}
.td-card input[type=text],.td-card input[type=time],.td-card textarea{font:inherit;font-size:16px;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#fff;color:inherit;box-sizing:border-box}
.td-card textarea{width:100%;min-height:150px;margin-top:8px}
.td-new input[type=text]{width:100%;margin-top:10px}
.td-btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}
.td-card button,.td-card .btnlike{font:inherit;font-weight:700;font-size:15px;border:1px solid var(--line);background:#fff;color:inherit;border-radius:999px;padding:8px 14px;cursor:pointer}
.td-card button.pri{background:var(--accent);border-color:var(--accent);color:#fff}
.td-card button.x{padding:6px 11px;font-weight:400}
.td-quick{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.td-quick a{display:block;border:1px solid var(--line);border-radius:12px;padding:12px;text-decoration:none;color:inherit;font-weight:700;background:#fff}
.td-quick a:hover{border-color:var(--accent)}
.td-quick a.main{grid-column:1/-1;background:var(--board);color:var(--chalk);border-color:var(--board);font-size:18px}
.td-quick a small{display:block;font-weight:400;font-size:13px;opacity:.7;margin-top:2px}
.td-cls{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:8px 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.td-cls b{font-size:17px;margin-right:auto}
.td-cls a{font-weight:700;font-size:14px}
.td-new summary{cursor:pointer;font-weight:700;color:var(--accent);margin-top:8px}
</style>
<script>(function(){
var $=function(i){return document.getElementById(i)},P=window.PPClasses;
function get(k,d){try{var v=JSON.parse(localStorage.getItem(k)||'null');return v==null?d:v}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var SAMPLE=[{t:'08:00',a:'Morning meeting'},{t:'08:20',a:'Math'},{t:'09:20',a:'Reading'},{t:'10:20',a:'Recess'},{t:'10:40',a:'Science'},{t:'11:40',a:'Lunch'},{t:'12:40',a:'Writing'},{t:'13:40',a:'Art'},{t:'14:40',a:'Pack up and goodbye'}];
var S=get('pp-today',null)||{week:false,all:SAMPLE,days:{}};
var DAYS=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function today(){var d=new Date().getDay();return S.week?(S.days[d]||(S.days[d]=JSON.parse(JSON.stringify(S.all)))):S.all}
function mins(t){var m=/^(\d{1,2}):(\d{2})/.exec(t||'');return m?+m[1]*60+ +m[2]:null}
function fmt(t){var m=mins(t);if(m==null)return'';var h=Math.floor(m/60),mm=m%60,ap=h<12?'am':'pm';return((h+11)%12+1)+':'+(mm<10?'0':'')+mm+' '+ap}
function left(n){return n<60?n+' min':Math.floor(n/60)+' h '+(n%60?n%60+' min':'')}
function esc(s){return P.esc(s)}
function sorted(){return today().filter(function(x){return mins(x.t)!=null&&x.a.trim()}).slice().sort(function(a,b){return mins(a.t)-mins(b.t)})}
function tick(){
 var d=new Date(),now=d.getHours()*60+d.getMinutes()+d.getSeconds()/60;
 $('tdClock').textContent=d.toLocaleTimeString([], {hour:'numeric',minute:'2-digit'});
 $('tdDate').textContent=d.toLocaleDateString([], {weekday:'long',month:'long',day:'numeric',year:'numeric'});
 var L=sorted(),cur=-1;for(var i=0;i<L.length;i++)if(mins(L[i].t)<=now)cur=i;
 var nowEl=$('tdNow'),nextEl=$('tdNext'),bar=$('tdBar');
 if(!L.length){nowEl.innerHTML='Add your schedule below';nextEl.textContent='';bar.style.width='0'}
 else if(cur<0){nowEl.innerHTML='Good morning!<small>The day starts at '+fmt(L[0].t)+'</small>';nextEl.textContent='First: '+L[0].a+' at '+fmt(L[0].t);bar.style.width='0'}
 else{var c=L[cur],n=L[cur+1];
  if(n){var st=mins(c.t),en=mins(n.t),rem=Math.ceil(en-now);nowEl.innerHTML=esc(c.a)+'<small>until '+fmt(n.t)+' · '+left(rem)+' left</small>';bar.style.width=Math.max(0,Math.min(100,(now-st)/(en-st)*100))+'%';nextEl.textContent='Next: '+n.a+' at '+fmt(n.t)}
  else{nowEl.innerHTML=esc(c.a)+'<small>since '+fmt(c.t)+'</small>';bar.style.width='100%';nextEl.textContent='That’s the last part of today.'}}
 $('tdAgenda').innerHTML=L.map(function(x,i){return'<div class="'+(i===cur?'on':'')+'"><b>'+fmt(x.t)+'</b><span>'+esc(x.a)+'</span></div>'}).join('');
}
function rows(){
 var L=today();
 $('tdRows').innerHTML=(S.week?'<p class="small muted" style="margin:4px 0">'+DAYS[new Date().getDay()]+'’s schedule</p>':'')+L.map(function(x,i){return'<div class="td-row"><input type="time" data-i="'+i+'" data-k="t" value="'+esc(x.t)+'" aria-label="Start time"><input type="text" data-i="'+i+'" data-k="a" value="'+esc(x.a)+'" placeholder="Activity" aria-label="Activity"><button type="button" class="x" data-del="'+i+'" aria-label="Remove">✕</button></div>'}).join('');
 $('tdWeek').checked=!!S.week;
}
$('tdRows').addEventListener('input',function(e){var t=e.target;if(t.dataset.i==null)return;today()[+t.dataset.i][t.dataset.k]=t.value;put('pp-today',S);tick()});
$('tdRows').addEventListener('click',function(e){var i=e.target.dataset.del;if(i==null)return;today().splice(+i,1);put('pp-today',S);rows();tick()});
$('tdAdd').onclick=function(){var L=today(),last=L.length?mins(L[L.length-1].t):480,m=Math.min(23*60+59,(last==null?480:last)+30);var hh=Math.floor(m/60),mm=m%60;L.push({t:(hh<10?'0':'')+hh+':'+(mm<10?'0':'')+mm,a:''});put('pp-today',S);rows();var r=$('tdRows').querySelectorAll('input[type=text]');if(r.length)r[r.length-1].focus()};
$('tdWeek').onchange=function(){S.week=this.checked;put('pp-today',S);rows();tick()};

// quick tools: the board first, then the tools used most recently, then the rest
var TOOLS=[['/tools/timer/','⏱ Timer'],['/tools/random-name-picker/','🎯 Name picker'],['/tools/spinner-wheel/','🎡 Spinner wheel'],['/tools/pomodoro-timer/','🍅 Pomodoro'],['/tools/animal-race/','🐢 Animal race'],['/tools/icebreaker-cards/','💬 Icebreakers'],['/tools/noise-meter/','🔊 Noise meter'],['/tools/dice/','🎲 Dice']];
var R=get('pp-recent',[]),hasBoard=false;try{hasBoard=!!localStorage.getItem('pizarrapad.v1')}catch(e){}
var order=TOOLS.slice().sort(function(a,b){var x=R.indexOf(a[0]),y=R.indexOf(b[0]);return(x<0?99:x)-(y<0?99:y)});
$('tdQuick').innerHTML='<a class="main" href="/board/">✏️ '+(hasBoard?'Continue your board':'Open the board')+'<small>'+(hasBoard?'Your pages are saved on this device':'Whiteboard, blackboard or greenboard')+'</small></a>'+order.map(function(t){return'<a href="'+t[0]+'">'+t[1]+(R.indexOf(t[0])>-1&&R.indexOf(t[0])<3?'<small>Used recently</small>':'')+'</a>'}).join('');

// my classes
var editing=null;
function classes(){
 var d=P.load();
 $('tdClasses').innerHTML=d.list.length?d.list.map(function(c){var q='?class='+encodeURIComponent(c.id);return'<div class="td-cls"><b>'+esc(c.name)+' <span class="small muted">· '+c.names.length+' students</span></b><a href="/tools/random-name-picker/'+q+'">🎯 Pick a name</a><a href="/tools/spinner-wheel/'+q+'">🎡 Wheel</a><a href="/tools/animal-race/'+q+'">🐢 Race</a><button type="button" data-ed="'+c.id+'">Edit</button><button type="button" class="x" data-rm="'+c.id+'" aria-label="Delete '+esc(c.name)+'">🗑</button></div>'}).join(''):'<p class="small muted">No classes yet. Add your first one below.</p>';
}
function formReset(){editing=null;$('tdCName').value='';$('tdCNames').value='';$('tdNewSum').textContent='+ Add a class';$('tdCSave').textContent='Save class'}
$('tdClasses').addEventListener('click',function(e){
 var d=P.load(),id=e.target.dataset.ed||e.target.dataset.rm;if(!id)return;var c=P.find(d,id);if(!c)return;
 if(e.target.dataset.ed){editing=id;$('tdCName').value=c.name;$('tdCNames').value=c.names.join('\n');$('tdNewSum').textContent='Edit '+c.name;$('tdCSave').textContent='Save changes';$('tdNewBox').open=true;$('tdCName').focus();return}
 if(e.target.dataset.sure===id){d.list=d.list.filter(function(x){return x.id!==id});if(d.active===id)d.active='';P.save(d);classes();return}
 e.target.dataset.sure=id;e.target.textContent='Delete?';setTimeout(function(){if(e.target.isConnected){e.target.textContent='🗑';delete e.target.dataset.sure}},3000);
});
$('tdCSave').onclick=function(){
 var nm=$('tdCName').value.trim(),n=P.names($('tdCNames').value);
 if(!nm){$('tdCInfo').textContent='Give the class a name.';$('tdCName').focus();return}
 if(!n.length){$('tdCInfo').textContent='Add at least one name.';$('tdCNames').focus();return}
 var d=P.load(),c=editing&&P.find(d,editing);
 if(c){c.name=nm;c.names=n}else{c={id:P.uid(),name:nm,names:n};d.list.push(c)}
 d.active=c.id;P.save(d);$('tdCInfo').textContent='Saved '+nm+' ('+n.length+' names).';formReset();$('tdNewBox').open=false;classes();
};
$('tdCCancel').onclick=function(){formReset();$('tdCInfo').textContent='';$('tdNewBox').open=false};

// backup and restore: every PizarraPad setting in this browser
$('tdBackup').onclick=function(){
 var o={app:'PizarraPad',saved:new Date().toISOString(),data:{}};
 try{for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(/^pp-|^pizarrapad/.test(k))o.data[k]=localStorage.getItem(k)}}catch(e){}
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o)],{type:'application/json'}));a.download='pizarrapad-backup-'+new Date().toISOString().slice(0,10)+'.json';document.body.appendChild(a);a.click();a.remove();
 $('tdBInfo').textContent='Backup saved ('+Object.keys(o.data).length+' items).';
};
$('tdRestore').onchange=function(){var f=this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){
 try{var o=JSON.parse(r.result);if(o.app!=='PizarraPad'||!o.data)throw 0;var n=0;for(var k in o.data)if(/^pp-|^pizarrapad/.test(k)){localStorage.setItem(k,o.data[k]);n++}
  $('tdBInfo').textContent='Restored '+n+' items. Reloading…';setTimeout(function(){location.reload()},900)}
 catch(e){$('tdBInfo').textContent='That file isn’t a PizarraPad backup.'}};r.readAsText(f);this.value=''};

rows();tick();classes();setInterval(tick,5000);
})();</script>'''

TEXT = '''<h2>How to use the Today screen</h2>
<ol><li><b>Add your schedule:</b> type the start time and name of each part of your day: morning meeting, math, recess, lunch and so on. Tick “a different schedule for each weekday” if your days change.</li>
<li><b>Show it on the projector:</b> tap <b>⛶ Full screen</b>. The class sees the time, what’s happening now, how many minutes are left, what’s next, and the whole day’s plan.</li>
<li><b>Save your classes:</b> add each class list once under <b>My classes</b>. Then load it in the name picker, spinner wheel or animal race with one tap, or straight from the buttons next to each class.</li>
<li><b>Jump into a tool:</b> the tools you use most move to the top, and <b>Continue your board</b> opens the lesson you were writing.</li></ol>
<h2>Why a visual schedule helps</h2>
<p>A schedule on the board answers “what are we doing next?” before anyone asks. It helps students manage transitions, gives younger children a sense of time, and supports students who feel anxious when they don’t know what’s coming. Many teachers also use the countdown to keep each lesson on time.</p>
<h2>Private by design</h2>
<p>Your schedule and class lists are saved only in this browser, on this device. Nothing is uploaded, and there’s no account to create. To move everything to a new computer, use <b>Download backup</b>, then <b>Restore</b> on the other computer. Clearing your browser data will remove them, so it’s a good idea to keep a backup.</p>'''
