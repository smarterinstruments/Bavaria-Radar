# What-if block for country radar pages: outage of a Silicon Atlas node or scenario -> domestic organisations affected
# (indication by taxonomy codes + Atlas routes; data <CC>/whatif.json from tools/make_whatif.py, embedded as D.whatif).
WI_CSS = """
.wi{margin:6px 0 18px}
.wi h2{margin:18px 0 8px}
.wi-ctl{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px;font-size:12.5px}
.wi-ctl label{display:flex;align-items:center;gap:6px;color:var(--muted);max-width:100%;min-width:0}
.wi-ctl select{font:inherit;font-size:12.5px;padding:6px 8px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);max-width:min(420px,calc(100vw - 90px));min-width:0}
.wi-kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:0 0 10px}
.wi-kpi .k{background:var(--card,var(--panel));border:1px solid var(--line);border-radius:10px;padding:8px 12px}
.wi-kpi .v{font-size:24px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}
.wi-kpi .v small{font-size:12px;color:var(--muted);font-weight:500}
.wi-kpi .l{font-size:12px;color:var(--muted);margin-top:2px}
.wi-desc{font-size:12.5px;color:var(--muted);line-height:1.45;margin:0 0 10px}
.wi-desc b{color:var(--ink)}
.wi-groups{display:flex;flex-direction:column;gap:8px}
.wi-g{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:8px 10px}
.wi-g h4{margin:0 0 6px;font-size:12px;font-weight:600;color:var(--muted);display:flex;justify-content:space-between;gap:8px}
.wi-g h4 code{font:11px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--accent);margin-right:6px}
.wi-g .vc-chips{display:flex;flex-wrap:wrap;gap:4px}
.wi-g .vc-chip.sec{opacity:.7;border-style:dashed}
.wi-top{margin-top:12px;overflow-x:auto}
.wi-top summary{cursor:pointer;font-weight:600;color:var(--accent);font-size:12.5px}
.wi-top table{width:100%;border-collapse:collapse;font-size:12px;margin-top:8px}
.wi-top th,.wi-top td{padding:4px 6px;border-bottom:1px solid var(--line2);text-align:left}
.wi-top th{color:var(--muted);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.03em}
.wi-top td.num,.wi-top th.num{text-align:right;font-variant-numeric:tabular-nums}
.wi-top tr{cursor:pointer}
.wi-top tr:hover td{background:var(--panel2)}
.wi-note{font-size:11.5px;color:var(--muted);margin:8px 0 0;line-height:1.4}
.wi-note a{color:var(--accent);text-decoration:none}
"""
WI_HTML = """    <div class="wi" id="whatif">
      <h2 id="whatifH"></h2>
      <p class="sub" id="whatifSub"></p>
      <div class="wi-ctl" id="wiCtl"></div>
      <div class="wi-kpi" id="wiKpi"></div>
      <p class="wi-desc" id="wiDesc"></p>
      <div class="wi-groups" id="wiGroups"></div>
      <details class="wi-top" id="wiTop"></details>
      <p class="wi-note" id="wiNote"></p>
    </div>
"""
WI_JS = r"""
const WIT={cs:{h:'Co kdyby: výpadek kritického uzlu',sub:'Výběr scénáře Silicon Atlasu nebo jednoho kritického uzlu ukáže, které organizace radaru na něm závisí: primárně = jejich segment odebírá hlavní výstup uzlu (matice závislostí mezi segmenty taxonomie v1.2), sekundárně = přes vedlejší segmenty uzlu. „Přímá vazba“ = uzel je spojen s uzlem v zemi trasou Atlasu. Jde o indikaci podle kódů a vazeb, ne o simulaci kapacit; kapacitní simulace je v Silicon Atlasu.',scen:'Scénář Atlasu',node:'Uzel',none:'– žádný –',affected:'zasažených organizací',prim:'primárně',sec:'sekundárně',comp:'z toho firmy',share:'podíl uzlu na světě',direct:'přímá vazba trasou',yes:'ano',no:'ne',disrupted:'Vyřazené uzly',strained:'Napjaté uzly',lead:'lhůta',cap:'kapacita',top:'Uzly s největším dopadem na organizace v zemi',rank:'#',nodeH:'Uzel',segH:'Segment',shareH:'Podíl',affH:'Zasaženo',primH:'primárně',linkH:'Trasa',note:'Závislosti podle matice segment → odběratelské segmenty (viz metodika); počty = organizace radaru, bez vah kapacit. Uzly a scénáře: Silicon Atlas (CNSC/Smarter Instruments); kandidáti uzlů čekají na validaci.',via:'přes',domestic:'Výpadek uzlu v zemi – dopad na vlastní organizace popisuje scénář Atlasu.',atlas:'Silicon Atlas',hub:'Kritické uzly v globální mapě'},
 en:{h:'What if: outage of a critical node',sub:'Pick a Silicon Atlas scenario or a single critical node to see which radar organisations depend on it: primary = their segment consumes the node’s main output (dependency matrix between taxonomy v1.2 segments), secondary = via the node’s secondary segments. “Direct link” = the node is connected to a node in the country by an Atlas route. This is an indication by codes and links, not a capacity simulation; the capacity simulation lives in Silicon Atlas.',scen:'Atlas scenario',node:'Node',none:'– none –',affected:'organisations affected',prim:'primary',sec:'secondary',comp:'of which companies',share:'node’s global share',direct:'direct route link',yes:'yes',no:'no',disrupted:'Disrupted nodes',strained:'Strained nodes',lead:'lead time',cap:'capacity',top:'Nodes with the largest impact on organisations in the country',rank:'#',nodeH:'Node',segH:'Segment',shareH:'Share',affH:'Affected',primH:'primary',linkH:'Route',note:'Dependencies per the segment → consuming-segments matrix (see method); counts = radar organisations, no capacity weights. Nodes and scenarios: Silicon Atlas (CNSC/Smarter Instruments); node candidates await validation.',via:'via',domestic:'Outage of a node inside the country – its impact on the country’s own organisations is described by the Atlas scenario.',atlas:'Silicon Atlas',hub:'Critical nodes on the global map'},
 de:{h:'Was wäre wenn: Ausfall eines kritischen Knotens',sub:'Wählen Sie ein Silicon-Atlas-Szenario oder einen kritischen Knoten: Welche Radar-Organisationen hängen davon ab? primär = ihr Segment bezieht den Hauptoutput des Knotens (Abhängigkeitsmatrix zwischen den Segmenten der Taxonomie v1.2), sekundär = über Nebensegmente des Knotens. „Direkte Verbindung“ = der Knoten ist per Atlas-Route mit einem Knoten im Land verbunden. Indikation nach Codes und Verbindungen, keine Kapazitätssimulation; diese liegt im Silicon Atlas.',scen:'Atlas-Szenario',node:'Knoten',none:'– keiner –',affected:'betroffene Organisationen',prim:'primär',sec:'sekundär',comp:'davon Unternehmen',share:'Weltanteil des Knotens',direct:'direkte Routenverbindung',yes:'ja',no:'nein',disrupted:'Ausgefallene Knoten',strained:'Belastete Knoten',lead:'Lieferzeit',cap:'Kapazität',top:'Knoten mit der größten Wirkung auf Organisationen im Land',rank:'#',nodeH:'Knoten',segH:'Segment',shareH:'Anteil',affH:'Betroffen',primH:'primär',linkH:'Route',note:'Abhängigkeiten nach der Matrix Segment → abnehmende Segmente (siehe Methodik); Zahlen = Radar-Organisationen, ohne Kapazitätsgewichte. Knoten und Szenarien: Silicon Atlas (CNSC/Smarter Instruments); Knotenkandidaten warten auf Validierung.',via:'über',domestic:'Ausfall eines Knotens im Land – die Wirkung auf die eigenen Organisationen beschreibt das Atlas-Szenario.',atlas:'Silicon Atlas',hub:'Kritische Knoten auf der globalen Karte'}};
let WISEL={kind:'scen',id:null};
function wiL(o){ return o?(o[LANG]||o.en||o.cs||''):''; }
function wiNodeName(id){ const W=D.whatif; const n=W.nodes.find(x=>x.id===id); return n?wiL(n.n):id; }
function renderWhatif(){ const el=$('whatif'); const W=D.whatif; if(!el) return; if(!W||!W.nodes){ el.style.display='none'; return; } const t=WIT[LANG]||WIT.en; $('whatifH').textContent=t.h; $('whatifSub').textContent=t.sub;
  if(!WISEL.id){ const s0=W.scenarios.find(s=>s.domestic_disrupted&&s.domestic_disrupted.length)||W.scenarios[0]; if(s0){ WISEL={kind:'scen',id:s0.id}; } else if(W.nodes.length){ WISEL={kind:'node',id:W.nodes[0].id}; } }
  const scOpts=W.scenarios.map(s=>`<option value="${esc(s.id)}"${WISEL.kind==='scen'&&WISEL.id===s.id?' selected':''}>${esc(wiL(s.short)||s.id)} (${s.affected})</option>`).join('');
  const ndOpts=W.nodes.filter(n=>!n.domestic).map(n=>`<option value="${esc(n.id)}"${WISEL.kind==='node'&&WISEL.id===n.id?' selected':''}>${esc(wiL(n.n))} (${n.affected})</option>`).join('');
  $('wiCtl').innerHTML=`<label>${esc(t.scen)} <select id="wiScen"><option value="">${esc(t.none)}</option>${scOpts}</select></label><label>${esc(t.node)} <select id="wiNode"><option value="">${esc(t.none)}</option>${ndOpts}</select></label>`;
  $('wiScen').onchange=e=>{ WISEL={kind:'scen',id:e.target.value||null}; if(!WISEL.id) WISEL={kind:'node',id:$('wiNode').value||null}; renderWhatif(); };
  $('wiNode').onchange=e=>{ WISEL={kind:'node',id:e.target.value||null}; if(!WISEL.id) WISEL={kind:'scen',id:$('wiScen').value||null}; renderWhatif(); };
  let hits=[], kpi='', desc='';
  if(WISEL.kind==='scen'&&WISEL.id){ const s=W.scenarios.find(x=>x.id===WISEL.id); if(s){ hits=s.hits;
    kpi=`<div class="k"><div class="v">${s.affected} <small>/ ${W.orgs}</small></div><div class="l">${esc(t.affected)}</div></div><div class="k"><div class="v">${s.primary} <small>+ ${s.affected-s.primary}</small></div><div class="l">${esc(t.prim)} + ${esc(t.sec)}</div></div><div class="k"><div class="v">${s.companies}</div><div class="l">${esc(t.comp)}</div></div>${s.lead?`<div class="k"><div class="v">${esc(String(s.lead))} <small>${esc(({cs:'týd.',en:'wks',de:'Wo.'})[LANG]||'wks')}</small></div><div class="l">${esc(t.lead)}</div></div>`:''}${s.cap?`<div class="k"><div class="v">${esc(String(s.cap))} <small>%</small></div><div class="l">${esc(t.cap)}</div></div>`:''}`;
    desc=`<b>${esc(wiL(s.name))}</b> – ${esc(wiL(s.severity))}. ${esc(wiL(s.desc))} <br><b>${esc(t.disrupted)}:</b> ${s.disrupted.map(wiNodeName).map(esc).join(', ')||'–'}${s.strained.length?` · <b>${esc(t.strained)}:</b> ${s.strained.map(wiNodeName).map(esc).join(', ')}`:''}${s.domestic_disrupted.length?`<br><i>${esc(t.domestic)}</i>`:''}${s.insight?`<br>${esc(wiL(s.insight))}`:''}`; } }
  else if(WISEL.kind==='node'&&WISEL.id){ const n=W.nodes.find(x=>x.id===WISEL.id); if(n){ hits=n.hits;
    kpi=`<div class="k"><div class="v">${n.affected} <small>/ ${W.orgs}</small></div><div class="l">${esc(t.affected)}</div></div><div class="k"><div class="v">${n.primary} <small>+ ${n.affected-n.primary}</small></div><div class="l">${esc(t.prim)} + ${esc(t.sec)}</div></div><div class="k"><div class="v">${n.companies}</div><div class="l">${esc(t.comp)}</div></div><div class="k"><div class="v">${n.share?n.share+' <small>%</small>':'–'}</div><div class="l">${esc(t.share)}</div></div><div class="k"><div class="v">${esc(n.direct?t.yes:t.no)}</div><div class="l">${esc(t.direct)}</div></div>`;
    desc=`<b>${esc(wiL(n.n))}</b>${n.cand?` <span class="chip cand" style="font-size:10px;padding:1px 5px">${esc((GEOT[LANG]||GEOT.en).cnd)}</span>`:''} · ${esc(n.city||'')}${n.country?', '+esc(n.country):''} · ${esc(n.seg)}${n.seg2?' + '+esc(n.seg2):''}${n.choke?` · ${esc(wiL(n.choke))}`:''}`; } }
  $('wiKpi').innerHTML=kpi; $('wiDesc').innerHTML=desc;
  const groups={}; hits.forEach(h=>{ (groups[h.code]=groups[h.code]||[]).push(h); });
  const codes=Object.keys(groups).sort((a,b)=>a.localeCompare(b,undefined,{numeric:true}));
  const nm=c=>{ const m=D.members.find(x=>x.code===c); return m?segName(m):''; };
  $('wiGroups').innerHTML=codes.map(c=>`<div class="wi-g"><h4><span><code>${esc(c)}</code>${esc(nm(c))}</span><span>${groups[c].length}</span></h4><div class="vc-chips">${groups[c].map(h=>{ const m=memById[h.id]||D.members.find(x=>x.oid===h.id); const id=m?m.id:h.id; return `<button class="vc-chip r${m?ringOf(m.id):4}${h.primary?'':' sec'}" data-go="${esc(id)}" title="${esc(m?m.n:h.id)} · ${esc(t.via)} ${esc(h.via)}${h.node?' · '+esc(wiNodeName(h.node)):''}" style="--c:var(--seg-${esc(m?m.s:'eco')})"><span class="d"></span>${esc(m?m.short:h.id)}</button>`; }).join('')}</div></div>`).join('');
  $('wiGroups').querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>goMember(b.dataset.go));
  const top=W.nodes.filter(n=>!n.domestic).slice(0,12);
  $('wiTop').innerHTML=`<summary>${esc(t.top)}</summary><table><thead><tr><th>${esc(t.rank)}</th><th>${esc(t.nodeH)}</th><th>${esc(t.segH)}</th><th class="num">${esc(t.shareH)}</th><th class="num">${esc(t.affH)}</th><th class="num">${esc(t.primH)}</th><th>${esc(t.linkH)}</th></tr></thead><tbody>${top.map((n,i)=>`<tr data-n="${esc(n.id)}"><td>${i+1}</td><td>${esc(wiL(n.n))}${n.cand?' (C)':''}</td><td>${esc(n.seg)}</td><td class="num">${n.share?n.share+' %':'–'}</td><td class="num">${n.affected}</td><td class="num">${n.primary}</td><td>${esc(n.direct?t.yes:t.no)}</td></tr>`).join('')}</tbody></table>`;
  $('wiTop').querySelectorAll('tr[data-n]').forEach(r=>r.onclick=()=>{ WISEL={kind:'node',id:r.dataset.n}; renderWhatif(); $('wiTop').open=true; });
  $('wiNote').innerHTML=esc(t.note)+(D.meta.hub?` · <a href="${esc(D.meta.hub)}#tab=nodes" target="_blank" rel="noopener">${esc(t.hub)} ↗</a>`:'')+` · <a href="https://silicon-atlas.ai.studio/" target="_blank" rel="noopener">${esc(t.atlas)} ↗</a>`; }
"""
