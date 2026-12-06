"""Version-2 blocks shared by the country page builder (global/tools/build_country_page.py) and the regional repo builders
(Saxony-Radar tools/build_sx.py, Bavaria-Radar tools/build_by_page.py): Chips Act footprint, changes since the last edition,
capacities, public programmes, taxonomy gap, what-if, validation box, programme/validation chips on cards, "validated only"
filter, "i" toggles for legends, embed-widget and brief boxes in About, phone title wrap, lede note.
inject(T, ccn, emb_url, chip_anchor) patches the page template text T and returns it; the data (D.gap, D.facilities, D.money,
D.whatif, D.diff, D.validation, D.meta.chipsact) are embedded by the caller. Expects the geo map already injected
("renderMap(); renderGeo(); }" in the render chain)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap_block import GAP_CSS, GAP_HTML, GAP_JS
from whatif_block import WI_CSS, WI_HTML, WI_JS
from money_block import MO_CSS, MO_HTML, MO_JS
from cap_block import CAP_CSS, CAP_HTML, CAP_JS
from diff_block import DF_CSS, DF_HTML, DF_JS
from val_block import VAL_CSS, VAL_HTML, VAL_JS
REGIONAL_PAIRS = [('v této zemi', 'v tomto regionu'), ('v zemi', 'v regionu'), ('celá země', 'celý region'), ('průměru zemí nebo země mezi', 'průměru radarů nebo region mezi'),
                  ('in this country', 'in this region'), ('in the country', 'in the region'), ("the country's", "the region's"), ('domestic link', 'link within the region'),
                  ('im Land', 'in der Region'), ('dieses Landes', 'dieser Region'), ('inländische Verbindung', 'Verbindung innerhalb der Region')]
def regionalize(js):
    """Block texts for a regional radar (German state): 'in the country' -> 'in the region' in CS/EN/DE."""
    for a, b in REGIONAL_PAIRS: js = js.replace(a, b)
    return js
OLD_LEDE='  <p class="lede" id="lede"></p>'
def inject(T, ccn, emb_url, chip_anchor='${bcaChip(m)}', regional=False):
  R=regionalize if regional else (lambda x: x)
  # ---- Chips Act footprint block in the Overview (from D.meta.chipsact, public sources only) ----
  OLD_STATS='    <div class="stats" id="stats"></div>'
  assert T.count(OLD_STATS)==1
  T=T.replace(OLD_STATS, OLD_STATS + '\n    <div class="cafoot" id="cafoot"></div>',1)
  CA_JS=r"""
const CAT={cs:{h:'Stopa Chips Act a IPCEI v zemi',foak:'FOAK fabriky',pl:'Pilotní linky',ccc:'Kompetenční centrum',det:'EuroCDP DET',ipcei:'Účastníci IPCEI',esra:'Regiony ESRA',sea:'Silicon Europe',of:'z 11',none:'žádná',src:'zdroj',note:'Veřejné zdroje: aCCCess (síť center a pilotních linek), CORDIS (účastníci linek – právní sídla), EuroCDP, národní seznamy IPCEI, ESRA, Silicon Europe. Pilotní linka se počítá, má-li v zemi jmenovaného účastníka.'},
 en:{h:'Chips Act & IPCEI footprint in the country',foak:'FOAK fabs',pl:'Pilot lines',ccc:'Competence centre',det:'EuroCDP DET',ipcei:'IPCEI participants',esra:'ESRA regions',sea:'Silicon Europe',of:'of 11',none:'none',src:'source',note:'Public sources: aCCCess (competence-centre and pilot-line network), CORDIS (pilot-line participants – legal seats), EuroCDP, national IPCEI lists, ESRA, Silicon Europe. A pilot line counts when it has a named participant in the country.'},
 de:{h:'Chips-Act- und IPCEI-Fußabdruck im Land',foak:'FOAK-Fabs',pl:'Pilotlinien',ccc:'Kompetenzzentrum',det:'EuroCDP DET',ipcei:'IPCEI-Teilnehmer',esra:'ESRA-Regionen',sea:'Silicon Europe',of:'von 11',none:'keine',src:'Quelle',note:'Öffentliche Quellen: aCCCess, CORDIS, EuroCDP, nationale IPCEI-Listen, ESRA, Silicon Europe. Eine Pilotlinie zählt, wenn sie einen benannten Teilnehmer im Land hat.'}};
function renderPolicy(){ const el=$('cafoot'); const p=D.meta.policy; if(!el||!p) return false; const L3=o=>o[LANG]||o.en;
  const lk=(u,txt)=>u?`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(txt)} ↗</a>`:esc(txt);
  const src={cs:'zdroj',en:'source',de:'Quelle'}[LANG]||'source';
  el.innerHTML=`<h2>${esc(L3(p.h))}</h2><div class="cagrid">${p.tiles.map(x=>`<div class="ca"><div class="v">${esc(x.v)}</div><div class="l">${esc(L3(x.l))}</div><div class="s">${esc(x.s)}${x.u?' · '+lk(x.u,src):''}</div></div>`).join('')}</div><p class="canote">${esc(L3(p.note))}</p>`; return true; }
function renderChipsAct(){ const el=$('cafoot'); if(!el) return; const c=D.meta.chipsactBlock||D.meta.chipsact; if(!c){ if(!renderPolicy()) el.innerHTML=''; return; } const t=CAT[LANG]||CAT.en;
  const hh=c.h?(c.h[LANG]||c.h.en):t.h, nn=c.note?(c.note[LANG]||c.note.en):t.note;   // regional radars carry their own heading and note
  const lk=(u,txt)=>u?`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(txt)} ↗</a>`:esc(txt);
  const tile=(v,l,sub)=>`<div class="ca"><div class="v">${v}</div><div class="l">${esc(l)}</div>${sub?`<div class="s">${sub}</div>`:''}</div>`;
  const pls=(c.pl||[]).map(p=>`<span title="${esc(p.sites)}">${lk(p.u,p.n)}</span>`).join(' · ');
  const h=[tile(c.foak||0,t.foak,c.foakNote?esc(c.foakNote):''),
           tile(`${(c.pl||[]).length} <small>${esc(t.of)}</small>`,t.pl,pls),
           tile(c.ccc?String(c.ccc.count||1):'0',t.ccc,c.ccc?`${lk(c.ccc.u,c.ccc.n)} – ${esc(c.ccc.host)}`:esc(t.none)),
           tile((c.det||[]).length,t.det,(c.det||[]).map(d=>`${lk(d.u,d.n)} – ${esc(d.host)}`).join('; ')||esc(t.none)),
           tile(c.ipcei?c.ipcei.n:0,t.ipcei,(c.ipcei&&c.ipcei.n?`${lk(c.ipcei.u,c.ipcei.prog)}: ${esc(c.ipcei.names)}`:esc((c.ipcei&&c.ipcei.note)||t.none))+(c.ipcei&&c.ipcei.astNote?`<br>${lk(c.ipcei.astU||'',c.ipcei.astNote)}`:'')),
           tile(c.esra?c.esra.n:0,t.esra,c.esra?`${lk(c.esra.u,c.esra.regions)}`:''),
           tile((c.sea&&c.sea.t)?'✓':'–',t.sea,c.sea?lk(c.sea.u,c.sea.t):'')].join('');
  el.innerHTML=`<h2>${esc(hh)}</h2><div class="cagrid">${h}</div><p class="canote">${esc(nn)}</p>`; }
"""
  T=T.replace("function renderAll() {",R(CA_JS)+"function renderAll() {",1)

  T=T.replace("</style>",".cafoot{margin:6px 0 18px}.cafoot h2{margin:18px 0 8px}.cagrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}.ca{background:var(--card,var(--panel));border:1px solid var(--line);border-radius:10px;padding:10px 12px;min-width:0}.ca .v{font-size:26px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}.ca .v small{font-size:13px;color:var(--muted);font-weight:500}.ca .l{font-weight:600;margin-top:2px}.ca .s{font-size:12px;color:var(--muted);line-height:1.35;margin-top:4px;overflow-wrap:anywhere}.ca .s a{color:var(--accent);text-decoration:none}.ca .s a:hover{text-decoration:underline}.canote{font-size:12px;color:var(--muted);margin:8px 0 0;line-height:1.4}\n</style>",1)
  # ---- polar radar: legend (levels, how to read, segments) on an "i" button inside the radar panel ----
  OLD_RW="""    <div class="radarwrap full">
      <div class="radar"><div id="radarSvg"></div><div class="tip" id="tip"></div></div>
    </div>
    <div class="key keyfull" id="key"></div><div class="seglist" id="seglist" hidden></div>"""
  if T.count(OLD_RW)==1: T=T.replace(OLD_RW,"""    <div class="radarwrap full">
      <div class="radar"><div id="radarSvg"></div><div class="tip" id="tip"></div>
        <button type="button" class="radar-i" id="radarIBtn" aria-label="legend">i</button>
        <div class="rkey" id="rkey"><p class="sub" id="radarSub2"></p><div class="key keyfull" id="key"></div><div class="seglist" id="seglist" hidden></div></div>
      </div>
    </div>""",1)
  T=T.replace("</style>","""#radarSub{display:none}
.rkey .key.keyfull{margin:0}
.radar-i{position:absolute;right:12px;top:12px;width:30px;height:30px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;font:600 13px/1 inherit;box-shadow:var(--shadow);z-index:3}
.radar-i.on{background:var(--blue);color:#fff;border-color:var(--blue)}
.rkey{display:none;position:absolute;right:12px;top:48px;width:min(380px,calc(100% - 24px));max-height:calc(100% - 60px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;box-shadow:var(--shadow);z-index:3}
.rkey.on{display:block}
.rkey .sub{margin:0 0 10px;font-size:12.5px}
@media (max-width:600px){.rkey{position:static;width:auto;max-height:none;margin-top:8px}}
</style>""",1)
  T=T.replace("function renderAll() {","""function radarLegendSync(){ const a=$('radarSub'), b=$('radarSub2'); if(a&&b) b.textContent=a.textContent; const bt=$('radarIBtn'), k=$('rkey'); if(bt&&!bt.dataset.bound){ bt.dataset.bound='1'; bt.title=({cs:'Legenda',en:'Legend',de:'Legende'})[LANG]||'Legend'; bt.onclick=()=>{ const on=k.classList.toggle('on'); bt.classList.toggle('on',on); }; } }
function renderAll() {""",1)
  assert T.count("renderMap(); renderGeo(); }")==1
  T=T.replace("renderMap(); renderGeo(); }","renderMap(); renderChipsAct(); renderGeo(); radarLegendSync(); }",1)
  # ---- taxonomy gap analysis block after the Chips Act / policy footprint ----
  OLD_CA='    <div class="cafoot" id="cafoot"></div>'
  assert T.count(OLD_CA)==1
  T=T.replace(OLD_CA, OLD_CA+'\n'+DF_HTML+CAP_HTML+MO_HTML+GAP_HTML+WI_HTML,1)
  OLD_TOPEND='      <div id="topList"></div>\n    </div>\n  </section>'
  assert T.count(OLD_TOPEND)==1
  T=T.replace(OLD_TOPEND,'      <div id="topList"></div>\n    </div>\n'+VAL_HTML+'  </section>',1)   # validation note at the very end of the Overview, as a compact box
  GAP_CCN=dict(ccn); GAP_CCN.update({'DE':{'cs':'Německo','en':'Germany','de':'Deutschland'},'LT':{'cs':'Litva','en':'Lithuania','de':'Litauen'},'LV':{'cs':'Lotyšsko','en':'Latvia','de':'Lettland'},'LU':{'cs':'Lucembursko','en':'Luxembourg','de':'Luxemburg'}})
  T=T.replace("function renderAll() {","const GAP_CCN="+json.dumps(GAP_CCN,ensure_ascii=False)+";\nfunction renderAll() {",1)
  T=T.replace("</style>",GAP_CSS+WI_CSS+MO_CSS+CAP_CSS+DF_CSS+VAL_CSS+"</style>",1)
  T=T.replace("function renderAll() {",R(GAP_JS+WI_JS+MO_JS+CAP_JS+DF_JS+VAL_JS)+"function renderAll() {",1)
  # programme and validation chips on the organisation card (after the organisation-type chip)
  assert T.count(chip_anchor)==1, chip_anchor
  T=T.replace(chip_anchor, chip_anchor+'${moneyChips(m)}${valChip(m)}',1)
  # Companies tab: "validated only" filter next to the segment select
  OLD_APPLY="document.querySelectorAll('#memberList .card').forEach(c=>{const v=c.dataset.cc||'';c.style.display=(!CC||v===CC||(CC==='2.4'&&v.startsWith('2.4')))?'':'none';});"
  assert T.count(OLD_APPLY)==1
  T=T.replace(OLD_APPLY,"document.querySelectorAll('#memberList .card').forEach(c=>{const v=c.dataset.cc||'';const ok=(!CC||v===CC||(CC==='2.4'&&v.startsWith('2.4')))&&(!window.VALONLY||c.querySelector('.chip.val:not(.pending)'));c.style.display=ok?'':'none';});",1)
  OLD_SEL="$('ccSel').onchange=e=>{CC=e.target.value;apply();};"
  assert T.count(OLD_SEL)==1
  T=T.replace(OLD_SEL,OLD_SEL+"const lb=document.createElement('label');lb.style.cssText='margin-left:12px;font-size:13px;color:var(--muted)';lb.innerHTML='<input type=\"checkbox\" id=\"valOnly\"'+(window.VALONLY?' checked':'')+'> '+(({cs:'jen ověřené partnerem',en:'validated by partner only',de:'nur vom Partner bestätigt'})[LANG]||'validated only');bar.appendChild(lb);$('valOnly').onchange=e=>{window.VALONLY=e.target.checked;apply();};",1)
  assert T.count("renderChipsAct(); renderGeo();")==1
  T=T.replace("renderChipsAct(); renderGeo();","renderChipsAct(); renderDiff(); renderCap(); renderMoney(); renderGap(); renderWhatif(); renderVal(); renderGeo();",1)   # gap heading must exist before the map builds its jump links
  # ---- all legends and explanatory sub-paragraphs behind an "i" button next to the heading (content first) ----
  T=T.replace("</style>","""p.sub{display:none}p.sub.on{display:block}
#vclegend{display:none}#vclegend.on{display:flex}
.sub-i{display:inline-block;vertical-align:middle;margin-left:10px;width:24px;height:24px;border-radius:7px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;font:600 12px/1 inherit;box-shadow:var(--shadow)}
.sub-i.on{background:var(--blue);color:#fff;border-color:var(--blue)}
</style>""",1)
  T=T.replace("function renderAll() {","""function subToggles(){ const lab=({cs:'Jak číst',en:'How to read',de:'Lesehilfe'})[LANG]||'How to read'; if($('mapSub')) $('mapSub').dataset.extra='vclegend';
  document.querySelectorAll('h2').forEach(h=>{ const nxt=h.nextElementSibling; const sub=nxt&&nxt.classList&&nxt.classList.contains('sub')&&nxt.id!=='radarSub'?nxt:null; if(!sub||!sub.textContent.trim()) return; if(h.querySelector('.sub-i')) return;
    const b=document.createElement('button'); b.type='button'; b.className='sub-i'+(sub.classList.contains('on')?' on':''); b.textContent='i'; b.title=lab; b.setAttribute('aria-label',lab);
    b.onclick=()=>{ const on=sub.classList.toggle('on'); b.classList.toggle('on',on); const ex=sub.dataset.extra&&$(sub.dataset.extra); if(ex) ex.classList.toggle('on',on); }; h.appendChild(b); }); }
function renderAll() {""",1)
  assert T.count("radarLegendSync();")==1
  T=T.replace("radarLegendSync();","radarLegendSync(); subToggles();",1)
  # ---- embeddable map widget: /<cc>/map.html (tools/build_embed.py) – snippet box in the About tab ----
  EMB_URL=emb_url
  EMB_T={'cs':{'h':'Mapa na vašem webu','p':'Mapu ekosystému lze vložit na vlastní stránku jako iframe (rámec). Zobrazuje stejná data jako radar; organizace otevírají kartu v radaru. Bez stahování dat, bez osobních údajů; atribuce CNSC / Smarter Instruments s.r.o. je součástí rámce.','open':'otevřít samostatnou mapu','copy':'kopírovat kód','ok':'zkopírováno'},
         'en':{'h':'The map on your website','p':'The ecosystem map can be embedded in your own page as an iframe. It shows the same data as the radar; organisations open their card in the radar. No data download, no personal data; the CNSC / Smarter Instruments s.r.o. attribution is part of the frame.','open':'open the standalone map','copy':'copy code','ok':'copied'},
         'de':{'h':'Die Karte auf Ihrer Website','p':'Die Ökosystem-Karte lässt sich als iframe in die eigene Seite einbetten. Sie zeigt dieselben Daten wie der Radar; Organisationen öffnen ihre Karte im Radar. Kein Datendownload, keine personenbezogenen Daten; die Attribution CNSC / Smarter Instruments s.r.o. ist Teil des Rahmens.','open':'eigenständige Karte öffnen','copy':'Code kopieren','ok':'kopiert'}}
  T=T.replace("</style>",""".embed{margin-top:4px}.embed pre{margin:8px 0 6px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--panel2);font:11.5px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre-wrap;overflow-wrap:anywhere;user-select:all}
.embed .row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;font-size:12.5px}.embed .row a{color:var(--blue);text-decoration:none;font-weight:600}
</style>""",1)
  T=T.replace("function renderAll() {","""const EMB_URL="""+json.dumps(EMB_URL)+""", EMB_T="""+json.dumps(EMB_T,ensure_ascii=False)+""";
const BRF_T={cs:{h:'Automatický brief',p:'Jednostránkové shrnutí radaru generované z dat každé edice: klíčová čísla, mapa, stopa veřejné politiky, struktura hodnotového řetězce a mezery, kapacity, programy, kritické uzly, změny a hlavní zprávy. Vhodné k tisku a k přeposlání.',html:'otevřít brief'},en:{h:'Automated brief',p:'A one-page summary generated from the data of every edition: key figures, map, public policy footprint, value-chain structure and gaps, capacity, programmes, critical nodes, changes and top news. Printable and easy to forward.',html:'open the brief'},de:{h:'Automatischer Brief',p:'Eine einseitige Zusammenfassung, die aus den Daten jeder Ausgabe erzeugt wird: Kennzahlen, Karte, Fußabdruck der öffentlichen Politik, Struktur der Wertschöpfungskette und Lücken, Kapazitäten, Programme, kritische Knoten, Änderungen und wichtigste Meldungen. Druckbar und leicht weiterzuleiten.',html:'Brief öffnen'}};
function renderEmbed(){ const a=$('about'); if(!a) return; const t=EMB_T[LANG]||EMB_T.en; const code=`<iframe src="${EMB_URL}?lang=${LANG}" width="100%" height="640" style="border:0;border-radius:12px" loading="lazy" title="${(D.meta.title&&(D.meta.title[LANG]||D.meta.title.en))||'map'}"></iframe>`;
  const box=document.createElement('div'); box.className='box embed'; box.innerHTML=`<h3>${esc(t.h)}</h3><p>${esc(t.p)}</p><pre id="embCode">${esc(code)}</pre><div class="row"><button type="button" class="vc-stbtn" id="embCopy">${esc(t.copy)}</button><a href="${EMB_URL}?lang=${LANG}" target="_blank" rel="noopener">${esc(t.open)} ↗</a></div>`;
  const cols=a.children; (cols[cols.length-1]||a).appendChild(box);
  const bt=BRF_T[LANG]||BRF_T.en; const bb=document.createElement('div'); bb.className='box embed'; bb.innerHTML=`<h3>${esc(bt.h)}</h3><p>${esc(bt.p)}</p><div class="row"><a href="brief.${LANG}.html" target="_blank" rel="noopener">${esc(bt.html)} ↗</a><a href="brief.pdf" target="_blank" rel="noopener">PDF ↗</a></div>`; (cols[cols.length-1]||a).appendChild(bb);
  $('embCopy').onclick=()=>{ const done=()=>{ $('embCopy').textContent=t.ok; setTimeout(()=>{ $('embCopy').textContent=t.copy; },1500); }; if(navigator.clipboard&&navigator.clipboard.writeText) navigator.clipboard.writeText(code).then(done,()=>{}); else { const r=document.createRange(); r.selectNodeContents($('embCode')); const s=getSelection(); s.removeAllRanges(); s.addRange(r); try{ document.execCommand('copy'); done(); }catch(e){} } }; }
function renderAll() {""",1)
  assert T.count("renderAbout(); renderMap();")==1
  T=T.replace("renderAbout(); renderMap();","renderAbout(); renderEmbed(); renderMap();",1)
  # ---- phones: the title wraps (the template keeps it on one line, which widened the page beyond the viewport) ----
  if "#h1t{white-space:normal!important}" not in T: T=T.replace("</style>","@media(max-width:700px){#h1t{white-space:normal!important}.eyebrow{flex-wrap:wrap;letter-spacing:.12em}}\n</style>",1)
  # ---- lede: methodological note behind an "i" next to the lede (Google Maps/Earth sentence stays visible) ----
  T=T.replace(OLD_LEDE, OLD_LEDE+'\n  <p class="sub lede-sub" id="ledeSub"></p>',1)
  T=T.replace("</style>",".lede-sub{font-size:13px;color:var(--muted);margin:2px 0 0}\n</style>",1)
  T=T.replace("  $('lede').textContent = L(D.meta.lede);","  $('lede').textContent = L(D.meta.lede); if($('ledeSub')){ const n=L(D.meta.ledeNote||''); $('ledeSub').textContent=n; let b=$('ledeI'); if(n&&!b){ b=document.createElement('button'); b.type='button'; b.id='ledeI'; b.className='sub-i'; b.textContent='i'; b.onclick=()=>{ const on=$('ledeSub').classList.toggle('on'); b.classList.toggle('on',on); }; $('lede').appendChild(b); } if(b){ b.title=({cs:'Jak data vznikla',en:'How the data was built',de:'Wie die Daten entstanden'})[LANG]||'How the data was built'; b.setAttribute('aria-label',b.title); b.classList.toggle('on',$('ledeSub').classList.contains('on')); } }",1)
  assert "id='ledeI'" in T
  return T
