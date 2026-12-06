# Capacity block for country radar pages (data <CC>/facilities.json from tools/make_facilities.py, embedded as D.facilities):
# manufacturing-type organisations with a status derived from dated public news, technology tokens, programme chips; table + map layer "new capacity".
CAP_CSS = """
.cap{margin:6px 0 18px}
.cap h2{margin:18px 0 8px}
.cap-kpi{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 10px}
.cap-kpi .k{background:var(--card,var(--panel));border:1px solid var(--line);border-radius:10px;padding:8px 12px;min-width:120px}
.cap-kpi .v{font-size:22px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}
.cap-kpi .l{font-size:12px;color:var(--muted);margin-top:2px}
.cap-f{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
.cap-f button{font:600 12px/1 inherit;padding:6px 10px;border-radius:999px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}
.cap-f button .n{opacity:.7;margin-left:5px;font-weight:500}
.cap-f button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.cap-f button i{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.cap-wrap{overflow:auto;border:1px solid var(--line);border-radius:10px}
.cap-table{width:100%;border-collapse:collapse;font-size:12px}
.cap-table th,.cap-table td{padding:5px 7px;border-bottom:1px solid var(--line2);text-align:left;vertical-align:top}
.cap-table th{color:var(--muted);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.03em;white-space:nowrap}
.cap-table .stt{display:inline-block;padding:2px 6px;border-radius:4px;font:600 11px/1.2 inherit;color:#fff;white-space:nowrap}
.cap-table .tech span{display:inline-block;font:11px ui-monospace,SFMono-Regular,Menlo,monospace;border:1px solid var(--line);border-radius:4px;padding:1px 4px;margin:1px 2px 1px 0}
.cap-table a{color:var(--accent);text-decoration:none}
.cap-table .nm{font-weight:600;cursor:pointer}
.cap-table .nm:hover{text-decoration:underline}
.cap-table .txt{color:var(--muted);font-size:11.5px;max-width:420px}
.cap-note{font-size:11.5px;color:var(--muted);margin:8px 0 0;line-height:1.4}
"""
CAP_HTML = """    <div class="cap" id="cap">
      <h2 id="capH"></h2>
      <p class="sub" id="capSub"></p>
      <div class="cap-kpi" id="capKpi"></div>
      <div class="cap-f" id="capF"></div>
      <div class="cap-wrap"><table class="cap-table" id="capTable"></table></div>
      <p class="cap-note" id="capNote"></p>
    </div>
"""
CAP_JS = r"""
const CAPT={cs:{h:'Kapacity a provozy',sub:'Výrobní provozy z datasetu radaru: faby a výrobci součástek (4.x), montáž, pouzdření a test (5.x), výroba waferů (3.1), výzkum a pilotní linky (7.1) a FOAK fabriky / pilotní linky z globální mapy. Stav se odvozuje jen z datovaných veřejných zpráv organizace (oznámeno → stavba → náběh → výroba); bez takové zprávy je provoz veden jako „v provozu (dle profilu)“. Technologie = pojmy nalezené v profilu (wafer, uzel, materiál, pouzdření). Nic se neodhaduje – kapacity v kusech ani investice nejsou doplňovány.',kinds:{fab:'Faby a výrobci součástek',osat:'Montáž a pouzdření',test:'Test',wafer:'Wafery',research:'Výzkum a pilotní linky'},st:{production:'výroba (dle zprávy)',ramp:'náběh',construction:'stavba',announced:'oznámeno',operating:'v provozu (dle profilu)'},all:'Vše',cols:{name:'Provoz',city:'Místo',kind:'Typ',tech:'Technologie',status:'Stav',date:'Datum',src:'Zdroj',prog:'Program'},note:'Stav podle poslední zprávy s klíčovými slovy (fab, plant, capacity, expansion…) – orientační, k validaci partnerem; datum = datum zprávy. Nové kapacity (oznámeno, stavba, náběh) jsou na mapě jako vrstva „nové kapacity“.',map:'nové kapacity (oznámeno · stavba · náběh)'},
 en:{h:'Capacity and facilities',sub:'Manufacturing-type facilities from the radar dataset: fabs and device makers (4.x), assembly, packaging and test (5.x), wafer plants (3.1), research and pilot lines (7.1) plus FOAK fabs / pilot lines from the global map. Status is derived only from the organisation’s dated public news (announced → construction → ramp → production); without such news a facility is listed as “in operation (per profile)”. Technology = terms found in the profile (wafer size, node, material, packaging). Nothing is estimated – unit capacities and investment amounts are not added.',kinds:{fab:'Fabs and device makers',osat:'Assembly and packaging',test:'Test',wafer:'Wafers',research:'Research and pilot lines'},st:{production:'production (per news)',ramp:'ramp',construction:'construction',announced:'announced',operating:'in operation (per profile)'},all:'All',cols:{name:'Facility',city:'Place',kind:'Kind',tech:'Technology',status:'Status',date:'Date',src:'Source',prog:'Programme'},note:'Status per the latest news item with facility keywords (fab, plant, capacity, expansion…) – indicative, to be validated by a partner; date = news date. New capacity (announced, construction, ramp) is shown on the map as the layer “new capacity”.',map:'new capacity (announced · construction · ramp)'},
 de:{h:'Kapazitäten und Standorte',sub:'Fertigungsstandorte aus dem Radar-Datensatz: Fabs und Bauelementehersteller (4.x), Montage, Packaging und Test (5.x), Waferwerke (3.1), Forschung und Pilotlinien (7.1) sowie FOAK-Fabs / Pilotlinien der globalen Karte. Der Status wird nur aus datierten öffentlichen Meldungen der Organisation abgeleitet (angekündigt → Bau → Hochlauf → Produktion); ohne solche Meldung gilt „in Betrieb (laut Profil)“. Technologie = Begriffe aus dem Profil (Wafergröße, Node, Material, Packaging). Nichts wird geschätzt – Stückkapazitäten und Investitionssummen werden nicht ergänzt.',kinds:{fab:'Fabs und Bauelementehersteller',osat:'Montage und Packaging',test:'Test',wafer:'Wafer',research:'Forschung und Pilotlinien'},st:{production:'Produktion (laut Meldung)',ramp:'Hochlauf',construction:'Bau',announced:'angekündigt',operating:'in Betrieb (laut Profil)'},all:'Alle',cols:{name:'Standort',city:'Ort',kind:'Art',tech:'Technologie',status:'Status',date:'Datum',src:'Quelle',prog:'Programm'},note:'Status laut jüngster Meldung mit Standort-Schlüsselwörtern (fab, plant, capacity, expansion…) – indikativ, von einem Partner zu validieren; Datum = Meldungsdatum. Neue Kapazitäten (angekündigt, Bau, Hochlauf) erscheinen auf der Karte als Ebene „neue Kapazitäten“.',map:'neue Kapazitäten (angekündigt · Bau · Hochlauf)'}};
const CAPCOL={production:'#2B8A3E',ramp:'#74B816',construction:'#E67700',announced:'#4C6EF5',operating:'#868E96'};
let CAPSEL=null;
function renderCap(){ const el=$('cap'); const F=D.facilities; if(!el) return; if(!F||!F.facilities||!F.facilities.length){ el.style.display='none'; return; } const t=CAPT[LANG]||CAPT.en; $('capH').textContent=t.h; $('capSub').textContent=t.sub;
  $('capKpi').innerHTML=Object.entries(F.stats.kinds).filter(([k,v])=>v).map(([k,v])=>`<div class="k"><div class="v">${v}</div><div class="l">${esc(t.kinds[k]||k)}</div></div>`).join('');
  const sts=['production','ramp','construction','announced','operating'];
  $('capF').innerHTML=`<button type="button" data-s="" class="${CAPSEL?'':'on'}">${esc(t.all)}<span class="n">${F.n}</span></button>`+sts.filter(s=>F.stats.status[s]).map(s=>`<button type="button" data-s="${s}" class="${CAPSEL===s?'on':''}"><i style="background:${CAPCOL[s]}"></i>${esc(t.st[s])}<span class="n">${F.stats.status[s]}</span></button>`).join('');
  $('capF').querySelectorAll('button').forEach(b=>b.onclick=()=>{ const v=b.dataset.s||null; CAPSEL=(CAPSEL===v)?null:v; renderCap(); });
  const rows=F.facilities.filter(f=>!CAPSEL||f.status===CAPSEL);
  const M=D.money; const pn=pid=>{ const p=M&&M.programmes.find(x=>x.id===pid); return p?(p.name[LANG]||p.name.en):pid; };
  $('capTable').innerHTML=`<thead><tr><th>${esc(t.cols.name)}</th><th>${esc(t.cols.city)}</th><th>${esc(t.cols.kind)}</th><th>${esc(t.cols.tech)}</th><th>${esc(t.cols.status)}</th><th>${esc(t.cols.date)}</th><th>${esc(t.cols.prog)}</th></tr></thead><tbody>${rows.map(f=>{ const m=memById[f.id]; return `<tr><td><span class="nm" data-go="${esc(m?m.id:'')}">${esc(m?m.short:f.name)}</span>${f.text?`<div class="txt">${esc(f.text)}${f.src?` <a href="${esc(f.src)}" target="_blank" rel="noopener">↗</a>`:''}</div>`:''}</td><td>${esc((f.city||'').replace(/\s*\([A-Z]{2}\)$/,''))}</td><td>${esc(t.kinds[f.kind]||f.kind)} <span style="color:var(--muted)">${esc(f.code)}</span></td><td class="tech">${f.tech.map(x=>`<span>${esc(x)}</span>`).join('')}</td><td><span class="stt" style="background:${CAPCOL[f.status]}">${esc(t.st[f.status]||f.status)}</span></td><td>${esc(f.date||'')}</td><td>${(f.prog||[]).map(pn).map(esc).join(', ')}</td></tr>`; }).join('')}</tbody>`;
  $('capTable').querySelectorAll('[data-go]').forEach(b=>{ if(b.dataset.go) b.onclick=()=>goMember(b.dataset.go); });
  $('capNote').textContent=t.note; }
"""
