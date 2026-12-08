"""Classroom tools, part 3: random group maker, scoreboard, coin flip, random number generator, stopwatch.
Same chalkboard card, Full screen button and helpers as tools_content.py."""
from tools_content import FS, CHIME

# ------------------------------------------------------------------ 1. random group maker
GROUPS = '''<div class="tool" id="gm">''' + FS + '''
 <div class="ed">
  <div class="clsbar" data-for="gmList"></div><textarea id="gmList" placeholder="Type or paste names, one per line"></textarea>
  <div class="tbar" style="margin-top:10px"><span class="seg"><button type="button" class="on" data-m="n">Number of groups</button><button type="button" data-m="s">People per group</button></span>
   <label><input type="number" id="gmNum" min="2" max="40" value="4" style="width:70px"></label>
   <label><input type="checkbox" id="gmLead"> Pick a leader in each group</label></div>
  <div class="tbar"><button class="go" type="button" id="gmGo">Make groups</button><button type="button" id="gmCopy">Copy groups</button></div>
  <p class="note" id="gmInfo"></p>
 </div>
 <div class="gm-out" id="gmOut"><p class="note" style="font-size:18px">Type the names above, then press <b>Make groups</b>.</p></div>
</div>
<style>
.tool [hidden]{display:none!important}
#gm input[type=number]{border-radius:10px;border:2px solid rgba(242,240,228,.3);background:rgba(0,0,0,.18);color:var(--chalk);font:inherit;font-size:17px;padding:5px 8px;text-align:center}
.seg{display:inline-flex;gap:6px}
.gm-out{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;margin-top:14px}
.gm-g{border:2px solid rgba(242,240,228,.35);border-radius:16px;padding:12px 14px;animation:gmIn .35s ease-out both}
.gm-g h3{margin:0 0 6px;font-family:var(--display);font-size:clamp(22px,2.6vw,34px);color:#F2C94C}
.gm-g ol{margin:0;padding-left:22px;font-size:clamp(17px,1.9vw,26px);line-height:1.35}.gm-g li.gl{font-weight:800}.gm-g li.gl::after{content:" ★";color:#F2C94C}
.tool:fullscreen .gm-out{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
@keyframes gmIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
</style>
<script>(()=>{''' + CHIME + '''
const $=i=>document.getElementById(i);let mode=store.get('pp-gm-mode','n'),last=[];
$('gmList').value=store.get('pp-gm-list','');$('gmNum').value=store.get('pp-gm-num','4');
const names=()=>$('gmList').value.split('\\n').map(s=>s.trim()).filter(Boolean);
function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const r=new Uint32Array(1);crypto.getRandomValues(r);const j=r[0]%(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function seg(){document.querySelectorAll('#gm .seg button').forEach(b=>b.classList.toggle('on',b.dataset.m===mode))}
function info(){const n=names().length,k=Math.max(1,+$('gmNum').value||1);if(!n){$('gmInfo').textContent='';return}
 const g=mode==='n'?Math.min(k,n):Math.ceil(n/k);$('gmInfo').textContent=n+' names → '+g+' group'+(g>1?'s':'')+' of about '+Math.round(n/g)}
function make(){const L=shuffle(names());if(L.length<2){$('gmOut').innerHTML='<p class="note" style="font-size:18px">Add at least 2 names.</p>';return}
 const k=Math.max(1,+$('gmNum').value||1),g=mode==='n'?Math.min(k,L.length):Math.ceil(L.length/k);const G=Array.from({length:g},()=>[]);L.forEach((x,i)=>G[i%g].push(x));last=G;
 const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 $('gmOut').innerHTML=G.map((m,i)=>{const ld=$('gmLead').checked?Math.floor(Math.random()*m.length):-1;return '<div class="gm-g" style="animation-delay:'+(i*.06)+'s"><h3>Group '+(i+1)+'</h3><ol>'+m.map((x,j)=>'<li'+(j===ld?' class="gl"':'')+'>'+esc(x)+'</li>').join('')+'</ol></div>'}).join('');chime()}
document.querySelectorAll('#gm .seg button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;store.set('pp-gm-mode',mode);seg();info()});
$('gmList').oninput=()=>{store.set('pp-gm-list',$('gmList').value);info()};$('gmNum').oninput=()=>{store.set('pp-gm-num',$('gmNum').value);info()};
$('gmGo').onclick=make;$('gmCopy').onclick=async()=>{if(!last.length)return;const t=last.map((m,i)=>'Group '+(i+1)+': '+m.join(', ')).join('\\n');try{await navigator.clipboard.writeText(t);$('gmCopy').textContent='Copied ✓'}catch(e){prompt('Copy:',t)}setTimeout(()=>$('gmCopy').textContent='Copy groups',1800)};
seg();info()})();</script>'''

GROUPS_TEXT = '''<h2>How to make random groups</h2>
<ol><li><b>Add your names.</b> Type or paste the class list, one name per line. If you saved a class in <a href="/today/">My classes</a>, pick it from the Class menu and the names fill in.</li>
<li><b>Choose how to split.</b> Pick <i>Number of groups</i> (for example 5 groups) or <i>People per group</i> (for example groups of 3).</li>
<li><b>Press Make groups.</b> The class is shuffled fairly and split as evenly as possible. Press it again for a new set.</li>
<li><b>Show it.</b> Press <b>Full screen</b> so the whole class can find their group on the projector, or <b>Copy groups</b> to paste them into a chat or document.</li></ol>
<h2>Why random groups work</h2>
<p>When students always choose their own groups, the same friends end up together and some students are left out. Random groups feel fair because nobody chose them, students learn to work with different classmates, and you save the minutes spent negotiating who goes where. Many teachers mix random groups with groups they plan themselves: random for quick activities and games, planned for long projects.</p>
<h2>Tips for group work</h2>
<ul><li><b>Groups of 3 or 4</b> work best for most tasks. Everyone has a role and nobody can hide.</li>
<li><b>Pick a leader</b> with the tick box. A star appears next to one name in each group, who collects materials or reports back.</li>
<li><b>Give each person a job:</b> reader, writer, timekeeper and reporter.</li>
<li><b>Time it.</b> Pair the groups with the <a href="/tools/timer/">countdown timer</a> or the <a href="/tools/pomodoro-timer/">Pomodoro timer</a> for stations.</li>
<li><b>Keep score.</b> For team games, use the <a href="/tools/scoreboard/">classroom scoreboard</a>.</li></ul>
<h2>Questions</h2>
<h3>Is it really random?</h3><p>Yes. The names are shuffled with your browser’s secure random number generator, so every arrangement is equally likely.</p>
<h3>What if the class doesn’t divide evenly?</h3><p>Some groups get one extra person. The groups never differ by more than one.</p>
<h3>Are the names saved or sent anywhere?</h3><p>They are saved only in this browser, so the list is there next time. Nothing is sent to us.</p>'''

# ------------------------------------------------------------------ 2. scoreboard
SCORE = '''<div class="tool" id="sb">''' + FS + '''
 <div class="tbar ed"><label>Teams <select id="sbN"><option>2</option><option>3</option><option selected>4</option><option>5</option><option>6</option><option>8</option></select></label>
  <label>Points per tap <select id="sbStep"><option>1</option><option>2</option><option>5</option><option>10</option></select></label>
  <button type="button" id="sbReset">Reset scores</button><button type="button" id="sbSort">Show ranking</button></div>
 <div class="sb-grid" id="sbGrid"></div>
 <p class="note ed">Tap a team name to rename it. Tap + or − to change the score. Scores are kept in this browser.</p>
</div>
<style>
.sb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.sb-t{border-radius:18px;padding:14px;text-align:center;border:3px solid var(--c);background:rgba(0,0,0,.12)}
.sb-t input{width:100%;text-align:center;background:transparent;border:0;border-bottom:2px dashed rgba(242,240,228,.3);color:var(--c);font:inherit;font-family:var(--display);font-size:clamp(22px,2.6vw,38px);padding:2px}
.sb-s{font-family:var(--display);font-size:clamp(70px,10vw,150px);line-height:1.05;margin:6px 0;transition:transform .15s}
.sb-s.bump{transform:scale(1.15)}
.sb-b{display:flex;gap:10px;justify-content:center}.sb-b button{font-size:28px!important;width:64px;height:56px;padding:0!important}
.sb-t.top{box-shadow:0 0 0 4px #F2C94C}.sb-t.top .sb-s::after{content:" 👑";font-size:.4em;vertical-align:middle}
</style>
<script>(()=>{''' + CHIME + '''
const $=i=>document.getElementById(i);const COL=['#F28B82','#7FD1E8','#F2C94C','#A8E6A1','#C9A7F5','#FFB570','#F5A3D3','#B8D4F5'];
let S=JSON.parse(store.get('pp-score','null')||'null')||{n:4,step:1,t:[]};
function ensure(){for(let i=0;i<8;i++)if(!S.t[i])S.t[i]={name:'Team '+(i+1),s:0}}
const save=()=>store.set('pp-score',JSON.stringify(S));
function draw(order){ensure();const T=S.t.slice(0,S.n).map((x,i)=>({...x,i}));const idx=order?T.slice().sort((a,b)=>b.s-a.s):T;const max=Math.max(...T.map(x=>x.s));
 $('sbGrid').innerHTML=idx.map(x=>'<div class="sb-t'+(max>0&&x.s===max?' top':'')+'" style="--c:'+COL[x.i]+'"><input value="'+x.name.replace(/"/g,'&quot;')+'" data-i="'+x.i+'" aria-label="Team name"><div class="sb-s" id="sbS'+x.i+'">'+x.s+'</div><div class="sb-b"><button type="button" data-d="-1" data-i="'+x.i+'" aria-label="Minus">−</button><button type="button" class="go" data-d="1" data-i="'+x.i+'" aria-label="Plus">+</button></div></div>').join('');
 $('sbGrid').querySelectorAll('input').forEach(e=>e.oninput=()=>{S.t[+e.dataset.i].name=e.value;save()});
 $('sbGrid').querySelectorAll('button').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;S.t[i].s+=(+b.dataset.d)*S.step;save();tick(b.dataset.d>0?988:440);draw();const el=$('sbS'+i);el.classList.add('bump');setTimeout(()=>el.classList.remove('bump'),150)})}
$('sbN').value=S.n;$('sbStep').value=S.step;
$('sbN').onchange=()=>{S.n=+$('sbN').value;save();draw()};$('sbStep').onchange=()=>{S.step=+$('sbStep').value;save()};
$('sbReset').onclick=()=>{if(!confirm('Set every team back to 0?'))return;S.t.forEach(x=>x.s=0);save();draw()};
$('sbSort').onclick=()=>{draw(true);chime()};draw()})();</script>'''

SCORE_TEXT = '''<h2>How to use the classroom scoreboard</h2>
<ol><li><b>Choose the number of teams</b>, from 2 to 8.</li>
<li><b>Rename the teams.</b> Tap “Team 1” and type a name, like a house name, a table number or a fun team name the class chooses.</li>
<li><b>Add points</b> with the + and − buttons. Change <i>Points per tap</i> to 5 or 10 for bigger games.</li>
<li><b>Show it full screen</b> on the projector. The leading team gets a gold outline and a crown.</li>
<li><b>Show ranking</b> puts the teams in order, from first to last, at the end of the game.</li></ol>
<h2>Games that work well with a scoreboard</h2>
<ul><li><b>Review quiz:</b> ask a question, the first team to answer correctly gets a point. Mix in harder “bonus” questions worth 5.</li>
<li><b>Spelling or math bee</b> in teams, taking turns.</li>
<li><b>Table points</b> for routines: the table that is ready first, cleans up best or works quietly earns a point.</li>
<li><b>Sports fest or house points</b> across a week, since the scores stay saved in the browser.</li>
<li><b>Debate rounds</b> scored by the class.</li></ul>
<p>Need teams first? Make them with the <a href="/tools/group-maker/">random group maker</a>. Need a fair way to decide who goes first? Use the <a href="/tools/coin-flip/">coin flip</a> or <a href="/tools/dice/">dice</a>.</p>
<h2>Keeping it positive</h2>
<p>Team points work best when they reward effort, teamwork and good behavior, not only right answers. Give every team a chance to score, keep games short, and celebrate the effort of the teams that didn’t win.</p>
<h2>Questions</h2>
<h3>Do the scores stay if I close the page?</h3><p>Yes. Scores and team names are saved in this browser until you press Reset scores.</p>
<h3>Can I use it on a phone and show it on the TV?</h3><p>Open it on the computer connected to the TV or projector and press Full screen. The buttons are big enough to tap on a touch screen too.</p>'''

# ------------------------------------------------------------------ 3. coin flip
COIN = '''<div class="tool" id="cf">''' + FS + '''
 <div class="tbar ed"><label>Heads says <input id="cfH" value="Heads" maxlength="20" style="width:120px"></label><label>Tails says <input id="cfT" value="Tails" maxlength="20" style="width:120px"></label></div>
 <div class="cf-stage"><div class="cf-coin" id="cfCoin"><div class="cf-f cf-h" id="cfFH">H</div><div class="cf-f cf-t" id="cfFT">T</div></div></div>
 <div class="big" id="cfRes" style="font-size:clamp(40px,7vw,90px);min-height:1.2em"></div>
 <div class="tbar"><button class="go" type="button" id="cfGo">Flip the coin</button><button type="button" id="cfClr">Clear tally</button></div>
 <p class="note" id="cfTally"></p>
</div>
<style>
#cf input{border-radius:10px;border:2px solid rgba(242,240,228,.3);background:rgba(0,0,0,.18);color:var(--chalk);font:inherit;font-size:16px;padding:5px 8px}
.cf-stage{perspective:900px;display:flex;justify-content:center;margin:10px 0}
.cf-coin{width:clamp(150px,22vw,260px);height:clamp(150px,22vw,260px);position:relative;transform-style:preserve-3d;transition:transform 1.6s cubic-bezier(.2,.8,.2,1)}
.cf-f{position:absolute;inset:0;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:var(--display);font-size:clamp(60px,9vw,110px);backface-visibility:hidden;box-shadow:inset 0 0 0 10px rgba(0,0,0,.12),0 10px 24px rgba(0,0,0,.3)}
.cf-h{background:radial-gradient(circle at 35% 30%,#FFE9A8,#E3B341 60%,#B8861B);color:#6B4A0B}
.cf-t{background:radial-gradient(circle at 35% 30%,#F1F3F5,#BFC5CC 60%,#8A939C);color:#3E464F;transform:rotateY(180deg)}
</style>
<script>(()=>{''' + CHIME + '''
const $=i=>document.getElementById(i);let rot=0,busy=false,T=JSON.parse(store.get('pp-coin','null')||'null')||{h:0,t:0};
$('cfH').value=store.get('pp-coin-h','Heads');$('cfT').value=store.get('pp-coin-t','Tails');
const lab=()=>{$('cfFH').textContent=($('cfH').value||'H').slice(0,1).toUpperCase();$('cfFT').textContent=($('cfT').value||'T').slice(0,1).toUpperCase()};
const tally=()=>{const n=T.h+T.t;$('cfTally').textContent=n?($('cfH').value||'Heads')+': '+T.h+' · '+($('cfT').value||'Tails')+': '+T.t+' · '+n+' flip'+(n>1?'s':''):''};
$('cfH').oninput=()=>{store.set('pp-coin-h',$('cfH').value);lab();tally()};$('cfT').oninput=()=>{store.set('pp-coin-t',$('cfT').value);lab();tally()};
$('cfGo').onclick=()=>{if(busy)return;busy=true;$('cfRes').textContent='';const r=new Uint32Array(1);crypto.getRandomValues(r);const heads=r[0]%2===0;
 const cur=Math.round(rot/180)%2===0;rot+=1800+(cur===heads?0:180);$('cfCoin').style.transform='rotateY('+rot+'deg)';
 let k=0;const tt=setInterval(()=>{tick(700+k*40);if(++k>8)clearInterval(tt)},150);
 setTimeout(()=>{busy=false;heads?T.h++:T.t++;store.set('pp-coin',JSON.stringify(T));$('cfRes').textContent=(heads?$('cfH').value:$('cfT').value)||(heads?'Heads':'Tails');chime();tally()},1650)};
$('cfClr').onclick=()=>{T={h:0,t:0};store.set('pp-coin',JSON.stringify(T));tally()};
document.addEventListener('keydown',e=>{if(e.code==='Space'&&!/INPUT|TEXTAREA|SELECT|BUTTON/.test(e.target.tagName)){e.preventDefault();$('cfGo').click()}});
lab();tally()})();</script>'''

COIN_TEXT = '''<h2>Flip a coin online</h2>
<p>Press <b>Flip the coin</b> (or the space bar) and the coin spins and lands on heads or tails. Each flip is a fair 50/50 chance, decided by your browser’s secure random number generator. A tally under the coin counts how many times each side has come up.</p>
<h2>Make it your own</h2>
<p>Change what each side says. Instead of Heads and Tails, try <i>Boys</i> and <i>Girls</i> to decide who presents first, <i>Team A</i> and <i>Team B</i>, <i>Yes</i> and <i>No</i>, or <i>Read</i> and <i>Write</i> for the next activity. The first letter appears on the coin and the full word shows as the result.</p>
<h2>Using a coin flip in class</h2>
<ul><li><b>Who goes first</b> in a game, a debate or a presentation.</li>
<li><b>Probability lessons:</b> ask students to predict how many heads you’ll get in 20 flips, then flip and compare with the tally. The more flips, the closer the result gets to half and half.</li>
<li><b>Quick decisions</b> the whole class can see are fair, like which of two songs to play or which book to read next.</li>
<li><b>True or false review:</b> flip to decide which team answers the next question.</li></ul>
<p>Need more than two choices? Try the <a href="/tools/dice/">dice</a>, the <a href="/tools/random-number-generator/">random number generator</a> or the <a href="/tools/spinner-wheel/">spinner wheel</a>.</p>
<h2>Questions</h2>
<h3>Is the coin flip fair?</h3><p>Yes. Every flip is independent, with exactly a 50% chance of each side. Getting several heads in a row is normal, and a good thing to discuss in a probability lesson.</p>
<h3>Does it work offline?</h3><p>Once the page has loaded, yes. Everything runs in your browser.</p>'''

# ------------------------------------------------------------------ 4. random number generator
RNG = '''<div class="tool" id="rn">''' + FS + '''
 <div class="tbar ed"><label>From <input type="number" id="rnLo" value="1" style="width:90px"></label><label>to <input type="number" id="rnHi" value="30" style="width:90px"></label>
  <label>How many <input type="number" id="rnK" value="1" min="1" max="50" style="width:70px"></label><label><input type="checkbox" id="rnNo" checked> No repeats</label></div>
 <div class="tbar ed" id="rnPre"><button type="button" data-r="1,10">1–10</button><button type="button" data-r="1,30">1–30 (class numbers)</button><button type="button" data-r="1,100">1–100</button><button type="button" data-r="1,6">Dice 1–6</button></div>
 <div class="big rn-out" id="rnOut">?</div>
 <div class="tbar"><button class="go" type="button" id="rnGo">Pick a number</button><button type="button" id="rnClr">Clear history</button></div>
 <p class="note" id="rnHist"></p>
</div>
<style>
#rn input[type=number]{border-radius:10px;border:2px solid rgba(242,240,228,.3);background:rgba(0,0,0,.18);color:var(--chalk);font:inherit;font-size:17px;padding:5px 8px;text-align:center}
.rn-out{font-size:clamp(90px,20vw,260px)}.rn-out.many{font-size:clamp(40px,7vw,96px);display:flex;flex-wrap:wrap;gap:.3em .5em;justify-content:center}
</style>
<script>(()=>{''' + CHIME + '''
const $=i=>document.getElementById(i);let H=JSON.parse(store.get('pp-rng-h','[]')),busy=false;
['rnLo','rnHi','rnK'].forEach(id=>{const v=store.get('pp-'+id,null);if(v!==null)$(id).value=v;$(id).oninput=()=>store.set('pp-'+id,$(id).value)});
const rnd=n=>{const r=new Uint32Array(1);crypto.getRandomValues(r);return r[0]%n};
const hist=()=>{$('rnHist').textContent=H.length?'Picked so far: '+H.join(', '):''};
document.querySelectorAll('#rnPre button').forEach(b=>b.onclick=()=>{const [a,c]=b.dataset.r.split(',');$('rnLo').value=a;$('rnHi').value=c;store.set('pp-rnLo',a);store.set('pp-rnHi',c)});
$('rnGo').onclick=()=>{if(busy)return;let lo=Math.ceil(+$('rnLo').value),hi=Math.floor(+$('rnHi').value);if(isNaN(lo)||isNaN(hi))return;if(lo>hi)[lo,hi]=[hi,lo];
 const k=Math.max(1,Math.min(50,+$('rnK').value||1)),no=$('rnNo').checked;let pool=[];for(let x=lo;x<=hi&&pool.length<100001;x++)if(!no||!H.includes(x))pool.push(x);
 if(!pool.length){$('rnOut').className='big rn-out many';$('rnOut').textContent='All numbers picked! Clear the history to start again.';return}
 const out=[];for(let i=0;i<k&&pool.length;i++){const j=rnd(pool.length);out.push(pool[j]);pool.splice(j,1)}
 busy=true;let n=0;const t=setInterval(()=>{$('rnOut').className='big rn-out'+(k>1?' many':'');$('rnOut').textContent=k>1?out.map(()=>lo+rnd(hi-lo+1)).join('  '):lo+rnd(hi-lo+1);tick(600+n*30);
  if(++n>12){clearInterval(t);$('rnOut').innerHTML=out.map(x=>'<span>'+x+'</span>').join('');H=H.concat(out);store.set('pp-rng-h',JSON.stringify(H.slice(-300)));hist();chime();busy=false}},70)};
$('rnClr').onclick=()=>{H=[];store.set('pp-rng-h','[]');hist();$('rnOut').className='big rn-out';$('rnOut').textContent='?'};
document.addEventListener('keydown',e=>{if(e.code==='Space'&&!/INPUT|TEXTAREA|SELECT|BUTTON/.test(e.target.tagName)){e.preventDefault();$('rnGo').click()}});
hist()})();</script>'''

RNG_TEXT = '''<h2>How to pick a random number</h2>
<ol><li><b>Set the range</b>, for example from 1 to 30, or tap a ready-made range.</li>
<li><b>Choose how many</b> numbers to pick at once, up to 50.</li>
<li>Leave <b>No repeats</b> ticked so a number already picked won’t come up again until you clear the history.</li>
<li>Press <b>Pick a number</b> or the space bar. Press <b>Full screen</b> to show it big on the projector.</li></ol>
<h2>Classroom uses</h2>
<ul><li><b>Call on students by class number</b> fairly. With No repeats on, everyone gets a turn before anyone is called twice.</li>
<li><b>Choose a question</b> from a numbered worksheet or a page in the book.</li>
<li><b>Raffles and door prizes:</b> number the tickets and pick several winners at once.</li>
<li><b>Math warm-ups:</b> pick two numbers and ask the class to add, multiply or compare them, or pick a number and find its factors.</li>
<li><b>Bingo:</b> set 1 to 75 and call the numbers one at a time. The history line keeps track of every number called.</li></ul>
<p>Prefer names to numbers? Use the <a href="/tools/random-name-picker/">random name picker</a> or the <a href="/tools/spinner-wheel/">spinner wheel</a>. For two choices, <a href="/tools/coin-flip/">flip a coin</a>.</p>
<h2>Questions</h2>
<h3>How random is it?</h3><p>The numbers come from your browser’s secure random number generator, so every number in the range is equally likely.</p>
<h3>Can I use negative numbers or big ranges?</h3><p>Yes. Any whole numbers work, for example −10 to 10, or 1 to 10,000.</p>
<h3>Is the history saved?</h3><p>Yes, in this browser only, so you can continue a bingo game or a calling order later. Clear it any time.</p>'''

# ------------------------------------------------------------------ 5. stopwatch
WATCH = '''<div class="tool" id="sw">''' + FS + '''
 <div class="big" id="swT" style="font-size:clamp(80px,17vw,230px);font-variant-numeric:tabular-nums">0:00.0</div>
 <div class="tbar"><button class="go" type="button" id="swGo">Start</button><button type="button" id="swLap">Lap</button><button type="button" id="swReset">Reset</button></div>
 <ol class="sw-laps" id="swLaps"></ol>
 <p class="note ed">Space bar: start and stop · L: lap · R: reset. It keeps counting even if you switch tabs.</p>
</div>
<style>
.sw-laps{max-width:520px;margin:10px auto 0;padding:0;list-style:none;font-size:clamp(17px,2vw,26px);font-variant-numeric:tabular-nums}
.sw-laps li{display:flex;justify-content:space-between;border-bottom:1px solid rgba(242,240,228,.2);padding:5px 4px}.sw-laps li b{color:#F2C94C}
</style>
<script>(()=>{''' + CHIME + '''
const $=i=>document.getElementById(i);let t0=0,acc=0,run=false,raf=0,laps=[];
const now=()=>acc+(run?Date.now()-t0:0);
const fmt=ms=>{const s=Math.floor(ms/1000),h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60,d=Math.floor(ms%1000/100);return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(x).padStart(2,'0')+'.'+d};
function draw(){$('swT').textContent=fmt(now());if(run)raf=requestAnimationFrame(draw)}
function lapsDraw(){$('swLaps').innerHTML=laps.map((l,i)=>'<li><span>Lap '+(i+1)+'</span><span>'+fmt(l-(laps[i-1]||0))+'</span><b>'+fmt(l)+'</b></li>').reverse().join('')}
$('swGo').onclick=()=>{if(run){acc=now();run=false;cancelAnimationFrame(raf);$('swGo').textContent='Resume'}else{t0=Date.now();run=true;$('swGo').textContent='Stop';draw()}tick(run?988:660)};
$('swLap').onclick=()=>{if(!run)return;laps.push(now());lapsDraw();tick(1200)};
$('swReset').onclick=()=>{run=false;acc=0;laps=[];cancelAnimationFrame(raf);$('swGo').textContent='Start';draw();lapsDraw()};
document.addEventListener('keydown',e=>{if(/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;if(e.code==='Space'){e.preventDefault();$('swGo').click()}else if(e.key==='l'||e.key==='L')$('swLap').click();else if(e.key==='r'||e.key==='R')$('swReset').click()});
draw()})();</script>'''

WATCH_TEXT = '''<h2>A big stopwatch for the classroom</h2>
<p>Press <b>Start</b> to count up from zero, and <b>Stop</b> to pause. <b>Lap</b> records a split time without stopping, and the list shows each lap and the total. Press <b>Full screen</b> to show the time large on the projector or TV, readable from the back of the room.</p>
<h2>When to count up instead of down</h2>
<p>A <a href="/tools/timer/">countdown timer</a> is best when there’s a time limit. A stopwatch is better when you want to measure how long something takes:</p>
<ul><li><b>Transitions:</b> time how long the class takes to line up, clean up or get ready, then try to beat the record tomorrow.</li>
<li><b>Reading fluency:</b> time a student reading a passage, then count words per minute.</li>
<li><b>Science experiments:</b> time how long ice takes to melt, how long a ball takes to roll, or a reaction to finish. Use laps for repeated trials.</li>
<li><b>PE and sports fest:</b> time relays and races, with a lap for each runner.</li>
<li><b>Speeches and presentations:</b> show the speaker how long they have been talking.</li></ul>
<h2>Keyboard shortcuts</h2>
<ul><li><b>Space bar:</b> start and stop</li><li><b>L:</b> record a lap</li><li><b>R:</b> reset</li></ul>
<h2>Questions</h2>
<h3>Does it keep time if I switch to another tab?</h3><p>Yes. The time is measured from the clock, not counted on the screen, so it stays accurate even when the tab is in the background.</p>
<h3>How precise is it?</h3><p>It shows tenths of a second, which is plenty for classroom timing.</p>'''

TOOLS_MORE2 = [
 ('/tools/group-maker/', 'Random Group Maker: Free Team Generator for the Classroom', 'Random group maker',
  'A free random group generator for teachers: paste your class list and split it into groups by number of groups or people per group. Pick a leader, show it full screen, copy the groups. No sign-up.', GROUPS, GROUPS_TEXT,
  'Split your class into random groups or teams, with a leader for each.'),
 ('/tools/scoreboard/', 'Classroom Scoreboard: Free Team Points Board for the Projector', 'Classroom scoreboard',
  'A free scoreboard for classroom games: 2 to 8 teams with names, big + and − buttons, a crown for the leader and a ranking. Full screen for the projector, saved in your browser.', SCORE, SCORE_TEXT,
  'Team points for review games, house points and quiz bees.'),
 ('/tools/coin-flip/', 'Flip a Coin: Free Heads or Tails Coin Toss for the Classroom', 'Coin flip',
  'Flip a coin online: a free, fair heads or tails coin toss with a 3D spinning coin, your own labels and a running tally. Big and full screen for the projector.', COIN, COIN_TEXT,
  'Heads or tails, with your own labels and a tally.'),
 ('/tools/random-number-generator/', 'Random Number Generator for the Classroom: Pick a Number (No Repeats)', 'Random number generator',
  'A free random number generator for teachers: pick one or many numbers in any range, with no repeats, a history and a big full-screen display. Great for calling class numbers, raffles and bingo.', RNG, RNG_TEXT,
  'Pick numbers in any range, with no repeats, for class numbers and raffles.'),
 ('/tools/stopwatch/', 'Online Stopwatch with Laps: Big Full-Screen Stopwatch for the Classroom', 'Stopwatch',
  'A free online stopwatch with laps for the classroom: big full-screen display, keyboard shortcuts and accurate timing even in a background tab. For transitions, reading fluency, experiments and PE.', WATCH, WATCH_TEXT,
  'Count up with laps, big on the projector.'),
]
