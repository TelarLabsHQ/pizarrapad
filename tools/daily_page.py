"""Word of the day and Question of the day: the card for the home page and Today screen, and the /word-of-the-day/ page.
The words and questions live in public/assets/daily.js and change each day on the teacher's device."""

CSS = '''<style>
.dly{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:0 0 18px}
.dly-c{position:relative;border:1px solid var(--line);border-radius:16px;padding:18px 20px;background:var(--card,#fff);display:flex;flex-direction:column;gap:6px}
.dly-c.w{border-top:5px solid #1D7A50}.dly-c.q{border-top:5px solid #E36414}
.dly-l{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.dly-w{font-size:34px;font-weight:700;line-height:1.1;margin:2px 0 0}.dly-w i{font-size:16px;font-weight:400;color:var(--muted);margin-left:8px}
.dly-m{margin:0;font-size:17px}.dly-e{margin:0;font-style:italic;color:var(--muted)}
.dly-qq{margin:0;font-size:21px;font-weight:700;line-height:1.3}
.dly-a{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:auto;padding-top:8px;font-size:15px;font-weight:700}
.dly-fs{border:1px solid var(--line);background:none;border-radius:999px;padding:5px 12px;font:inherit;font-size:14px;font-weight:700;cursor:pointer;color:inherit}
.dly-c:fullscreen{justify-content:center;align-items:center;text-align:center;padding:6vh 8vw;background:#203A2F;color:#F2F0E4;border:0;gap:2vh}
.dly-c:fullscreen .dly-l{color:#FFE16B;font-size:2.4vh}.dly-c:fullscreen .dly-w{font-size:12vh}.dly-c:fullscreen .dly-w i{font-size:3.5vh;color:#B5F0C8}
.dly-c:fullscreen .dly-m{font-size:4.6vh;max-width:40ch}.dly-c:fullscreen .dly-e{font-size:3.6vh;color:#B5F0C8;max-width:46ch}.dly-c:fullscreen .dly-qq{font-size:7vh;max-width:22ch}
.dly-c:fullscreen .dly-a{display:none}
</style>'''

def card(more=True):
    m = '<a href="/word-of-the-day/">More words and questions</a>' if more else ''
    return f'''{CSS}<div class="dly">
<div class="dly-c w" id="dlyW"><span class="dly-l">Word of the day</span><p class="dly-w"><span data-d="word">curious</span><i data-d="pos">adjective</i></p><p class="dly-m" data-d="meaning">Wanting to know or learn about something.</p><p class="dly-e" data-d="example">Mia was curious about how plants drink water, so she asked her teacher.</p>
<div class="dly-a"><a href="/board/?tpl=word">Put it on the board</a><button type="button" class="dly-fs" data-fs="dlyW">⛶ Full screen</button>{m}</div></div>
<div class="dly-c q" id="dlyQ"><span class="dly-l">Question of the day</span><p class="dly-qq" data-d="q">If you could have any superpower for one day, what would it be and why?</p>
<div class="dly-a"><button type="button" class="dly-fs" data-fs="dlyQ">⛶ Full screen</button>{m}</div></div>
</div>
<script src="/assets/daily.js"></script><script>(function(){{if(!window.PPDaily)return;var w=PPDaily.word(),q=PPDaily.question();
function set(k,v){{var e=document.querySelector('[data-d="'+k+'"]');if(e)e.textContent=v}}set('word',w.word);set('pos',w.pos);set('meaning',w.meaning);set('example','“'+w.example+'”');set('q',q);
document.querySelectorAll('.dly-fs').forEach(function(b){{b.onclick=function(){{var c=document.getElementById(b.dataset.fs);if(c.requestFullscreen)c.requestFullscreen();else if(c.webkitRequestFullscreen)c.webkitRequestFullscreen()}}}});}})();</script>'''

PAGE = card(more=False) + '''
<h2>This week’s words</h2>
<p class="muted">Missed a day? Here are the words and questions from the last seven days.</p>
<div id="dlyPast" class="dly-past"></div>
<style>.dly-past{display:grid;gap:10px;margin:0 0 24px}.dly-past div{border:1px solid var(--line);border-radius:12px;padding:12px 14px}.dly-past b{font-size:19px}.dly-past small{color:var(--muted);display:block;font-weight:700;font-size:13px;text-transform:uppercase;letter-spacing:.05em}.dly-past p{margin:4px 0 0}</style>
<script>(function(){if(!window.PPDaily)return;var h='';for(var i=1;i<=7;i++){var d=new Date();d.setDate(d.getDate()-i);var w=PPDaily.word(d);
h+='<div><small>'+d.toLocaleDateString([], {weekday:'long',month:'short',day:'numeric'})+'</small><b>'+w.word+'</b> <span class="muted">('+w.pos+')</span><p>'+w.meaning+'</p><p class="muted">Question: '+PPDaily.question(d)+'</p></div>'}
document.getElementById('dlyPast').innerHTML=h})();</script>
<h2>How to use the word of the day</h2>
<ol><li><b>Show it as students come in.</b> Tap <b>Full screen</b> or <b>Put it on the board</b> to open a ready-made page with the word, its meaning and an example, plus space to write and draw.</li>
<li><b>Say it together</b> and clap the syllables. Ask who has heard it before, and where.</li>
<li><b>Read the example sentence,</b> then ask students to write their own sentence with the word.</li>
<li><b>Draw it.</b> A quick sketch helps younger students remember the meaning.</li>
<li><b>Use it all day.</b> Give a point or a sticker whenever someone uses the word correctly in class.</li></ol>
<p>The words are chosen for students from about grade 2 to grade 8: describing words like <i>vivid</i> and <i>resilient</i>, science words like <i>hypothesis</i> and <i>habitat</i>, and everyday words for feelings and friendship like <i>empathy</i> and <i>gratitude</i>.</p>
<h2>How to use the question of the day</h2>
<ul><li><b>Morning meeting:</b> put the question on the screen and give everyone 30 seconds to think before anyone answers.</li>
<li><b>Turn and talk:</b> students share their answer with a partner, then a few pairs share with the class.</li>
<li><b>Journal warm-up:</b> students write three sentences answering the question. It’s a quick daily writing habit.</li>
<li><b>Exit question:</b> use it at the end of the day as a calm way to close.</li>
<li><b>Pick who answers fairly</b> with the <a href="/tools/random-name-picker/">random name picker</a> or the <a href="/tools/spinner-wheel/">spinner wheel</a>.</li></ul>
<h2>More ready-made board pages</h2>
<p>On the board, open the <b>⋯</b> menu and choose a template. Each one opens on a new page, ready to write on:</p>
<ul><li><a href="/board/?tpl=morning">Morning message</a>: a greeting with today’s date, today’s plan and a reminder.</li>
<li><a href="/board/?tpl=word">Word of the day</a>: today’s word, meaning and example, with space for a sentence and a drawing.</li>
<li><a href="/board/?tpl=kwl">KWL chart</a>: what we Know, what we Want to know, and what we Learned.</li>
<li><a href="/board/?tpl=exit">Exit ticket</a>: 3 things I learned, 2 things I found interesting, 1 question I still have.</li>
<li><a href="/board/?tpl=week">Weekly calendar</a>: Monday to Friday with dates, today highlighted.</li></ul>
<p>Start each morning on the <a href="/today/">Today screen</a>: your schedule, today’s word and question, and your class lists in one place.</p>'''
