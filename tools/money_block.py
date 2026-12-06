# Public-money map block for country radar pages (data <CC>/money.json from tools/make_money.py, embedded as D.money):
# programmes with radar organisations (IPCEI, pilot lines, CCC, DET, FOAK, Silicon Europe, programme-linked investments, national strategy)
# + programme chips on organisation cards.
MO_CSS = """
.mo{margin:6px 0 18px}
.mo h2{margin:18px 0 8px}
.mo-kpi{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 10px}
.mo-kpi .k{background:var(--card,var(--panel));border:1px solid var(--line);border-radius:10px;padding:8px 12px;min-width:150px}
.mo-kpi .v{font-size:24px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}
.mo-kpi .v small{font-size:12px;color:var(--muted);font-weight:500}
.mo-kpi .l{font-size:12px;color:var(--muted);margin-top:2px}
.mo-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}
.mo-p{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:8px 10px;min-width:0}
.mo-p h4{margin:0 0 6px;font-size:13px;display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.mo-p h4 .kind{font:600 10px/1 inherit;padding:2px 5px;border-radius:4px;border:1px solid var(--line);color:var(--muted);margin-left:6px;vertical-align:middle}
.mo-p h4 a{color:var(--accent);text-decoration:none;font-size:11.5px;white-space:nowrap}
.mo-p .vc-chips{display:flex;flex-wrap:wrap;gap:4px}
.mo-p .un{font-size:11.5px;color:var(--muted);margin-top:6px}
.mo-note{font-size:11.5px;color:var(--muted);margin:8px 0 0;line-height:1.4}
.chip.prog{border:1px solid var(--blue);color:var(--blue);background:transparent;font-weight:500}
"""
MO_HTML = """    <div class="mo" id="money">
      <h2 id="moneyH"></h2>
      <p class="sub" id="moneySub"></p>
      <div class="mo-kpi" id="moKpi"></div>
      <div class="mo-grid" id="moGrid"></div>
      <p class="mo-note" id="moNote"></p>
    </div>
"""
MO_JS = r"""
const MOT={cs:{h:'Veřejné peníze a programy',sub:'Které organizace radaru figurují ve veřejných programech – jen z veřejných seznamů: účastníci IPCEI (BMWK/BMWE a národní seznamy), účastníci pilotních linek Chips Act (CORDIS), hostitelé kompetenčních center (acccess.eu) a EuroCDP DET, FOAK rozhodnutí Komise, partneři Silicon Europe, investice z radaru s vazbou na program a zmínky národní strategie v profilech a zprávách. Neveřejná matchmakingová data se nepoužívají; částky podpory se neodhadují.',k1:'organizací v programech',k2:'programů',eu:'EU',nat:'národní',un:'bez shody v radaru',src:'zdroj',note:'Přiřazení podle názvů organizací (právní forma odstraněna); u pilotních linek jde o účastníky dle CORDIS (sídlo, ne nutně místo v zemi). Stav {d}.'},
 en:{h:'Public money and programmes',sub:'Which radar organisations appear in public programmes – from public lists only: IPCEI participants (BMWK/BMWE and national lists), Chips Act pilot-line participants (CORDIS), competence-centre hosts (acccess.eu) and EuroCDP DETs, Commission FOAK decisions, Silicon Europe partners, radar investments linked to a programme and national-strategy mentions in profiles and news. Non-public matchmaking data are not used; support amounts are not estimated.',k1:'organisations in programmes',k2:'programmes',eu:'EU',nat:'national',un:'no match in the radar',src:'source',note:'Matched by organisation name (legal form stripped); pilot-line participants per CORDIS (legal seat, not necessarily a site in the country). As of {d}.'},
 de:{h:'Öffentliche Mittel und Programme',sub:'Welche Radar-Organisationen in öffentlichen Programmen auftreten – nur aus öffentlichen Listen: IPCEI-Teilnehmer (BMWK/BMWE und nationale Listen), Teilnehmer der Chips-Act-Pilotlinien (CORDIS), Träger der Kompetenzzentren (acccess.eu) und EuroCDP-DETs, FOAK-Entscheidungen der Kommission, Silicon-Europe-Partner, Radar-Investitionen mit Programmbezug und Erwähnungen der nationalen Strategie in Profilen und Meldungen. Nicht-öffentliche Matchmaking-Daten werden nicht verwendet; Förderbeträge werden nicht geschätzt.',k1:'Organisationen in Programmen',k2:'Programme',eu:'EU',nat:'national',un:'ohne Treffer im Radar',src:'Quelle',note:'Zuordnung nach Organisationsnamen (Rechtsform entfernt); Pilotlinien-Teilnehmer laut CORDIS (Sitz, nicht zwingend ein Standort im Land). Stand {d}.'}};
function moName(p){ return p.name[LANG]||p.name.en||p.name.cs; }
function moneyChips(m){ const M=D.money; if(!M||!M.badges||!M.badges[m.id]) return ''; const t=MOT[LANG]||MOT.en; return M.badges[m.id].map(pid=>{ const p=M.programmes.find(x=>x.id===pid); return p?`<span class="chip prog" title="${esc(t.h)}">${esc(moName(p))}</span>`:''; }).join(''); }
function renderMoney(){ const el=$('money'); const M=D.money; if(!el) return; if(!M||!M.programmes||!M.programmes.length){ el.style.display='none'; return; } const t=MOT[LANG]||MOT.en; $('moneyH').textContent=t.h; $('moneySub').textContent=t.sub;
  $('moKpi').innerHTML=`<div class="k"><div class="v">${M.orgs_in_programmes} <small>/ ${M.orgs_total}</small></div><div class="l">${esc(t.k1)}</div></div><div class="k"><div class="v">${M.programmes.length}</div><div class="l">${esc(t.k2)}</div></div>`;
  $('moGrid').innerHTML=M.programmes.map(p=>`<div class="mo-p"><h4><span>${esc(moName(p))} <span class="kind">${esc(p.kind==='eu'?t.eu:t.nat)}</span> <span style="color:var(--muted);font-weight:500">${p.n}</span></span>${p.url?`<a href="${esc(p.url)}" target="_blank" rel="noopener">${esc(t.src)} ↗</a>`:''}</h4><div class="vc-chips">${p.orgs.map(o=>{ const m=memById[o.id]; if(!m) return ''; return `<button class="vc-chip r${ringOf(m.id)}" data-go="${esc(m.id)}" title="${esc(o.note||m.n)}" style="--c:var(--seg-${esc(m.s)})"><span class="d"></span>${esc(m.short)}</button>`; }).join('')}</div>${p.unmatched&&p.unmatched.length?`<div class="un">${esc(t.un)}: ${p.unmatched.map(u=>esc(u.split(' – ')[0])).join(', ')}</div>`:''}</div>`).join('');
  $('moGrid').querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>goMember(b.dataset.go));
  $('moNote').textContent=t.note.replace('{d}',M.read||''); }
"""
