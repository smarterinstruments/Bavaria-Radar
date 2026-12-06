# "What changed since the previous edition" block for country radar pages (data <CC>/diff.json from tools/make_diff.py, embedded as D.diff).
DF_CSS = """
.df{margin:6px 0 18px}
.df h2{margin:18px 0 8px}
.df-kpi{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 10px}
.df-kpi .k{background:var(--card,var(--panel));border:1px solid var(--line);border-radius:10px;padding:8px 12px;min-width:130px}
.df-kpi .v{font-size:22px;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}
.df-kpi .l{font-size:12px;color:var(--muted);margin-top:2px}
.df details{margin:0 0 8px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:8px 10px;overflow-x:auto}
.df summary{cursor:pointer;font-weight:600;font-size:13px}
.df summary .n{color:var(--muted);font-weight:500;margin-left:6px}
.df .vc-chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px}
.df table{width:100%;border-collapse:collapse;font-size:12px;margin-top:8px}
.df th,.df td{padding:4px 6px;border-bottom:1px solid var(--line2);text-align:left;vertical-align:top}
.df th{color:var(--muted);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.03em}
.df code{font:11px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--accent)}
.df .nm{font-weight:600;cursor:pointer}.df .nm:hover{text-decoration:underline}
.df-note{font-size:11.5px;color:var(--muted);margin:8px 0 0;line-height:1.4}
"""
DF_HTML = """    <div class="df" id="diff">
      <h2 id="diffH"></h2>
      <p class="sub" id="diffSub"></p>
      <div class="df-kpi" id="dfKpi"></div>
      <div id="dfBody"></div>
      <p class="df-note" id="dfNote"></p>
    </div>
"""
DF_JS = r"""
const DFT={cs:{h:'Co se změnilo od minulé edice',sub:'Rozdíl mezi touto a předchozí edicí radaru: přidané a odebrané organizace, změny zařazení (kód taxonomie, město, typ) a zprávy datované po předchozí edici. Organizace se párují podle názvu (bez právní formy) a webu; první edice nemá s čím srovnávat.',added:'Nové organizace',removed:'Odebrané organizace',changed:'Změny zařazení',news:'Nové zprávy',first:'První edice – zatím není s čím srovnávat.',prev:'Předchozí edice',cols:{org:'Organizace',what:'Co',from:'Dříve',to:'Nyní'},f:{code:'kód',city:'město',type:'typ'},more:'dalších',note:'Srovnání {a} ({ad}, {an} org.) → {b} ({bd}, {bn} org.). Snímek každé edice se ukládá, další srovnání bude s touto edicí.'},
 en:{h:'What changed since the previous edition',sub:'Difference between this and the previous edition of the radar: organisations added and removed, classification changes (taxonomy code, city, type) and news items dated after the previous edition. Organisations are matched by name (legal form stripped) and website; a first edition has nothing to compare with.',added:'New organisations',removed:'Removed organisations',changed:'Classification changes',news:'New news items',first:'First edition – nothing to compare with yet.',prev:'Previous edition',cols:{org:'Organisation',what:'What',from:'Before',to:'Now'},f:{code:'code',city:'city',type:'type'},more:'more',note:'Comparison {a} ({ad}, {an} orgs) → {b} ({bd}, {bn} orgs). A snapshot of every edition is kept; the next comparison will be against this one.'},
 de:{h:'Was sich seit der letzten Ausgabe geändert hat',sub:'Unterschied zwischen dieser und der vorherigen Radar-Ausgabe: hinzugekommene und entfernte Organisationen, Änderungen der Zuordnung (Taxonomie-Code, Stadt, Typ) und Meldungen mit Datum nach der vorherigen Ausgabe. Organisationen werden nach Namen (ohne Rechtsform) und Website abgeglichen; eine erste Ausgabe hat keinen Vergleich.',added:'Neue Organisationen',removed:'Entfernte Organisationen',changed:'Zuordnungsänderungen',news:'Neue Meldungen',first:'Erste Ausgabe – noch kein Vergleich möglich.',prev:'Vorherige Ausgabe',cols:{org:'Organisation',what:'Was',from:'Vorher',to:'Jetzt'},f:{code:'Code',city:'Stadt',type:'Typ'},more:'weitere',note:'Vergleich {a} ({ad}, {an} Org.) → {b} ({bd}, {bn} Org.). Von jeder Ausgabe wird ein Schnappschuss gespeichert; der nächste Vergleich erfolgt gegen diese Ausgabe.'}};
function renderDiff(){ const el=$('diff'); const X=D.diff; if(!el) return; if(!X){ el.style.display='none'; return; } const t=DFT[LANG]||DFT.en; $('diffH').textContent=t.h; $('diffSub').textContent=t.sub;
  if(!X.prev){ $('dfKpi').innerHTML=''; $('dfBody').innerHTML=`<p class="df-note">${esc(t.first)}</p>`; $('dfNote').textContent=''; return; }
  $('dfKpi').innerHTML=[[X.added.length,t.added],[X.removed.length,t.removed],[X.changed.length,t.changed],[X.news_n,t.news]].map(([v,l])=>`<div class="k"><div class="v">${v}</div><div class="l">${esc(l)}</div></div>`).join('');
  const chip=a=>{ const m=a.id&&memById[a.id]; return m?`<button class="vc-chip r${ringOf(m.id)}" data-go="${esc(m.id)}" title="${esc(m.n)} · ${esc(a.city||'')}" style="--c:var(--seg-${esc(m.s)})"><span class="d"></span>${esc(m.short)}</button>`:`<span class="vc-chip" style="pointer-events:none"><span class="d"></span>${esc(a.name)}${a.code?` <code>${esc(a.code)}</code>`:''}</span>`; };
  let h='';
  if(X.added.length) h+=`<details open><summary>${esc(t.added)}<span class="n">${X.added.length}</span></summary><div class="vc-chips">${X.added.map(chip).join('')}</div></details>`;
  if(X.removed.length) h+=`<details><summary>${esc(t.removed)}<span class="n">${X.removed.length}</span></summary><div class="vc-chips">${X.removed.map(chip).join('')}</div></details>`;
  if(X.changed.length) h+=`<details><summary>${esc(t.changed)}<span class="n">${X.changed.length}</span></summary><table><thead><tr><th>${esc(t.cols.org)}</th><th>${esc(t.cols.what)}</th><th>${esc(t.cols.from)}</th><th>${esc(t.cols.to)}</th></tr></thead><tbody>${X.changed.flatMap(c=>c.changes.map(([f,a,b])=>`<tr><td><span class="nm" data-go="${esc(c.id||'')}">${esc((c.id&&memById[c.id]&&memById[c.id].short)||c.name)}</span></td><td>${esc(t.f[f]||f)}</td><td>${f==='code'?`<code>${esc(a)}</code>`:esc(a)}</td><td>${f==='code'?`<code>${esc(b)}</code>`:esc(b)}</td></tr>`)).join('')}</tbody></table></details>`;
  if(X.news.length) h+=`<details><summary>${esc(t.news)}<span class="n">${X.news_n}</span></summary><table><tbody>${X.news.map(n=>`<tr><td style="white-space:nowrap">${esc(n.d||'')}</td><td><span class="nm" data-go="${esc(n.id||'')}">${esc((n.id&&memById[n.id]&&memById[n.id].short)||n.name)}</span></td><td>${esc(n.text)}</td></tr>`).join('')}${X.news_n>X.news.length?`<tr><td></td><td colspan="2" style="color:var(--muted)">+${X.news_n-X.news.length} ${esc(t.more)}</td></tr>`:''}</tbody></table></details>`;
  $('dfBody').innerHTML=h; $('dfBody').querySelectorAll('[data-go]').forEach(b=>{ if(b.dataset.go) b.onclick=()=>goMember(b.dataset.go); });
  $('dfNote').textContent=t.note.replace('{a}',X.prev.edition||'').replace('{ad}',X.prev.updated||'').replace('{an}',X.prev.orgs).replace('{b}',X.edition||'').replace('{bd}',X.updated||'').replace('{bn}',X.orgs_now); }
"""
