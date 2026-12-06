# Partner-validation badge for country radar pages: data <CC>/validation.json (maintained from partner feedback, optional):
# {"partner": {"name": "...", "url": "..."}, "date": "YYYY-MM-DD", "scope": {"cs":..,"en":..,"de":..}, "orgs": {"<member id or dataset id>": {"status": "validated|corrected|rejected", "date": "...", "note": "..."}}}
# Members get m.val = {s, by, d, note}; cards show a chip; the Companies tab gets a "validated only" filter; a block in the Overview carries the counts and method.
VAL_CSS = """
.chip.val{border:1px solid var(--ok,#1a7f37);color:var(--ok,#1a7f37);background:transparent;font-weight:500}
.chip.val.corrected{border-color:var(--warn);color:var(--warn)}
.chip.val.pending{border-color:var(--line);color:var(--muted)}
.vl{margin:22px 0 6px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel2,var(--panel));font-size:12.5px}
.vl-row{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px}
.vl-h{font-weight:700;color:var(--ink)}
.vl-kpi{display:inline-flex;flex-wrap:wrap;gap:4px 14px;color:var(--muted)}
.vl-kpi .k b{color:var(--ink);font-variant-numeric:tabular-nums}
.vl-i{margin-left:auto}
.vl-txt{margin:6px 0 0;color:var(--muted);line-height:1.45}
.vl-txt a{color:var(--accent);text-decoration:none}
.vl-sub{margin:6px 0 0;font-size:12px}
"""
VAL_HTML = """    <div class="vl" id="val">
      <div class="vl-row"><span class="vl-h" id="valH"></span><span class="vl-kpi" id="vlKpi"></span><button type="button" class="sub-i vl-i" id="valI">i</button></div>
      <p class="vl-txt" id="vlTxt"></p>
      <p class="sub vl-sub" id="valSub"></p>
    </div>
"""
VAL_JS = r"""
const VLT={cs:{h:'Validace partnerem v zemi',sub:'Každý záznam radaru vzniká rešerší CNSC ve veřejných zdrojích a je označen jako „k validaci“, dokud ho nepotvrdí partner v zemi (kompetenční centrum Chips Act, klastr nebo agentura). Partner dostane export k validaci, vrátí verdikt ověřeno / opraveno / vyřadit a odznak se objeví na kartě organizace; opravy se promítnou v další edici. Ověření se týká zařazení do taxonomie, identity a webu organizace – ne hodnocení firmy.',validated:'ověřeno partnerem',corrected:'opraveno partnerem',pending:'k validaci',rejected:'vyřazeno',k:'organizací ověřeno',partner:'Partner validace',none:'zatím žádný partner – radar je v náhledu; validace začne po dohodě s partnerem v zemi (poptávka: info@semicz.cz).',scope:'Rozsah',asof:'stav'},
 en:{h:'Validation by a partner in the country',sub:'Every radar record comes from CNSC research in public sources and is marked “awaiting validation” until a partner in the country (Chips Act competence centre, cluster or agency) confirms it. The partner receives a validation export, returns a verdict validated / corrected / remove, and the badge appears on the organisation card; corrections are applied in the next edition. Validation covers taxonomy classification, identity and website of the organisation – not a rating of the company.',validated:'validated by partner',corrected:'corrected by partner',pending:'awaiting validation',rejected:'removed',k:'organisations validated',partner:'Validation partner',none:'no partner yet – the radar is a preview; validation starts once a partner in the country is agreed (enquiries: info@semicz.cz).',scope:'Scope',asof:'as of'},
 de:{h:'Validierung durch einen Partner im Land',sub:'Jeder Radar-Eintrag stammt aus CNSC-Recherchen in öffentlichen Quellen und ist als „zur Validierung“ markiert, bis ein Partner im Land (Chips-Act-Kompetenzzentrum, Cluster oder Agentur) ihn bestätigt. Der Partner erhält einen Validierungsexport, gibt das Urteil bestätigt / korrigiert / entfernen zurück, und das Abzeichen erscheint auf der Organisationskarte; Korrekturen fließen in die nächste Ausgabe ein. Die Validierung betrifft Taxonomie-Zuordnung, Identität und Website – keine Bewertung des Unternehmens.',validated:'vom Partner bestätigt',corrected:'vom Partner korrigiert',pending:'zur Validierung',rejected:'entfernt',k:'Organisationen bestätigt',partner:'Validierungspartner',none:'noch kein Partner – der Radar ist eine Vorschau; die Validierung beginnt nach Vereinbarung mit einem Partner im Land (Anfragen: info@semicz.cz).',scope:'Umfang',asof:'Stand'}};
function valChip(m){ const t=VLT[LANG]||VLT.en; const v=m.val; if(v&&v.s==='validated') return `<span class="chip val" title="${esc(v.by||'')} ${esc(v.d||'')}">${esc(t.validated)}</span>`; if(v&&v.s==='corrected') return `<span class="chip val corrected" title="${esc(v.by||'')} ${esc(v.d||'')}">${esc(t.corrected)}</span>`; return `<span class="chip val pending">${esc(t.pending)}</span>`; }
function renderVal(){ const el=$('val'); if(!el) return; const t=VLT[LANG]||VLT.en; const V=D.validation||null; $('valH').textContent=t.h; $('valSub').textContent=t.sub;
  const n=D.members.length, nv=D.members.filter(m=>m.val&&m.val.s==='validated').length, nc=D.members.filter(m=>m.val&&m.val.s==='corrected').length;
  $('vlKpi').innerHTML=`<span class="k"><b>${nv} / ${n}</b> ${esc(t.k)}</span>`+(nc?`<span class="k"><b>${nc}</b> ${esc(t.corrected)}</span>`:'')+`<span class="k"><b>${n-nv-nc}</b> ${esc(t.pending)}</span>`;
  const bi=$('valI'); if(bi&&!bi.dataset.b){ bi.dataset.b='1'; bi.onclick=()=>{ const on=$('valSub').classList.toggle('on'); bi.classList.toggle('on',on); }; } if(bi){ bi.title=({cs:'Jak validace probíhá',en:'How validation works',de:'Wie die Validierung abläuft'})[LANG]||'How validation works'; bi.setAttribute('aria-label',bi.title); }
  $('vlTxt').innerHTML=V&&V.partner?`<b>${esc(t.partner)}:</b> ${V.partner.url?`<a href="${esc(V.partner.url)}" target="_blank" rel="noopener">${esc(V.partner.name)} ↗</a>`:esc(V.partner.name)}${V.date?` · ${esc(t.asof)} ${esc(V.date)}`:''}${V.scope?` · ${esc(t.scope)}: ${esc(V.scope[LANG]||V.scope.en||'')}`:''}`:`<b>${esc(t.partner)}:</b> ${esc(t.none)}`; }
"""
