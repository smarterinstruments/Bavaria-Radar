# Geographic map block for country radar pages: inserted at the top of the Overview (first thing a visitor
# coming from the hub map sees). Data: <CC>/geo.json from tools/gen_geo.mjs (country outline, organisations per
# city = GeoNames city centres, hub layers present in the country, Silicon Atlas candidate nodes).
# Used by build_country_page.py: from geo_block import GEO_CSS, GEO_HTML, GEO_JS
GEO_CSS = """
:root{--accent:var(--blue)}
.geo{margin:6px 0 14px}
.geo h2.geo-h{display:none}
.geo-wrap{display:block}
.geo-map{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;user-select:none;-webkit-user-select:none}
.geo-map svg#geoSvg{touch-action:none}
.geo-map svg{display:block;width:100%;height:auto;aspect-ratio:var(--asp,2.2);max-height:560px;cursor:grab;background:var(--panel2)}
@media (max-width:600px){.geo-map svg{aspect-ratio:auto;height:300px}}
.geo-map svg.drag{cursor:grabbing}
.geo-map .nb{fill:var(--line2);stroke:var(--panel);stroke-width:1;vector-effect:non-scaling-stroke}
.geo-map .host{fill:var(--line);stroke:none}
.geo-map .nb.st{fill:var(--line);stroke:var(--panel2);stroke-width:1}
.geo-map .co{fill:var(--ring3);fill-opacity:.38;stroke:var(--ring2);stroke-width:1.2;vector-effect:non-scaling-stroke}
.geo-map .cty circle.d{stroke:#fff;stroke-width:1.6;cursor:pointer}
.geo-map .cty text{font:600 11px Inter,system-ui,sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round;pointer-events:none}
.geo-map .cty text.cnt{font:700 10px Inter,system-ui,sans-serif;fill:#fff;stroke:none;text-anchor:middle;dominant-baseline:central}
.geo-map .cty.qdim{opacity:.15}
.geo-map .cty.sel circle.d{stroke:var(--ink);stroke-width:2.4}
.geo-map .poi .sh{cursor:pointer;stroke:#fff;stroke-width:1.2}
.geo-map .rt path.ln{fill:none;stroke-linecap:round;cursor:pointer;vector-effect:non-scaling-stroke}
.geo-map .rt path.hit{fill:none;stroke:transparent;stroke-width:12px;vector-effect:non-scaling-stroke;cursor:pointer}
.geo-map .rt.cand path.ln{stroke-dasharray:5 4}
.geo-map .rt text{font:600 10.5px Inter,system-ui,sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round;pointer-events:none}
.geo-map .rt text .d{fill:var(--muted);font-weight:500}
.geo-map .poi text{font:600 10.5px Inter,system-ui,sans-serif;fill:#E03131;paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round;pointer-events:none}
.geo-ctl{position:absolute;right:8px;top:8px;display:flex;flex-direction:column;gap:4px;z-index:5}
.geo-ctl button,.geo-foci button{font:600 13px/1 inherit;width:30px;height:30px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;box-shadow:var(--shadow)}
.geo-foci{display:flex;flex-wrap:wrap;gap:4px;padding:6px 8px;border-top:1px solid var(--line)}
.geo-foci:empty{display:none}
.geo-tax{display:flex;flex-wrap:wrap;gap:4px;align-items:center;padding:6px 8px;border-top:1px solid var(--line);font-size:11.5px;color:var(--muted)}
.geo-tax button{font:600 11.5px/1 inherit;padding:5px 9px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.geo-tax button .n{opacity:.65;margin-left:4px;font-weight:500}
.geo-tax button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.geo-tax select{font:inherit;font-size:11.5px;padding:4px 6px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);max-width:260px}
.geo-foci button{width:auto;height:auto;padding:5px 9px;font-size:11.5px;font-weight:600;border-radius:999px}
.geo-foci button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.geo-map .tip{max-width:300px}
.geo-loupe{position:absolute;display:none;width:300px;background:var(--panel);border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);overflow:hidden;z-index:6;cursor:zoom-in}
.geo-loupe.on{display:block}
.geo-loupe .lh{font:600 11.5px/1.3 Inter,system-ui,sans-serif;padding:6px 10px;border-bottom:1px solid var(--line);color:var(--ink);display:flex;justify-content:space-between;gap:8px}
.geo-loupe .lh span{color:var(--muted);font-weight:500;white-space:nowrap}
.geo-loupe svg{display:block;width:300px;height:220px;background:var(--panel2)}
.geo-loupe .nb{fill:var(--line2);stroke:var(--panel);stroke-width:1;vector-effect:non-scaling-stroke}
.geo-loupe .host{fill:var(--line);stroke:none}
.geo-loupe .co{fill:var(--ring3);fill-opacity:.38;stroke:var(--ring2);stroke-width:1.2;vector-effect:non-scaling-stroke}
.geo-loupe .cty circle.d{stroke:#fff;stroke-width:1.6}
.geo-loupe .cty text{font:600 11px Inter,system-ui,sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round;pointer-events:none}
.geo-loupe .cty text.cnt{font:700 10px Inter,system-ui,sans-serif;fill:#fff;stroke:none;text-anchor:middle;dominant-baseline:central}
.geo-loupe .poi .sh{stroke:#fff;stroke-width:1.2}
@media (hover:none){.geo-loupe{display:none!important}}
.geo-map .tip .links{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:6px}
.geo-map .tip .links a{color:var(--accent);text-decoration:none;font-weight:600}
.geo-map .tip.pin{pointer-events:auto}
.geo-map .tip .act{color:var(--muted);font-size:11px;margin-top:4px}
.geo-side{position:absolute;right:48px;top:8px;width:min(320px,calc(100% - 64px));max-height:calc(100% - 16px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;min-width:0;font-size:12.5px;box-shadow:var(--shadow);z-index:4}
.geo-side[hidden]{display:none}
.geo-side .geo-x{position:absolute;right:6px;top:6px;width:24px;height:24px;border-radius:6px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;font:600 13px/1 inherit}
.geo-capkey{display:flex;flex-wrap:wrap;gap:4px 12px;margin:-2px 0 6px 26px;font-size:11.5px;color:var(--muted)}.geo-capkey span{display:inline-flex;align-items:center;gap:4px}.geo-capkey svg{width:14px;height:14px}
.geo-legend{position:absolute;left:8px;top:8px;width:min(360px,calc(100% - 64px));max-height:calc(100% - 16px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-size:12.5px;box-shadow:var(--shadow);z-index:4;display:none}
.geo-legend.on{display:block}
.geo-legend h3{margin:0 0 6px;font-size:14px}
.geo-legend p{margin:8px 0 0;color:var(--muted);line-height:1.4;font-size:12px}
.geo-legend .geo-leg{display:flex;flex-direction:column;gap:5px;margin:0;color:var(--muted);font-size:12px}
.geo-legend .geo-leg label{display:flex;align-items:center;gap:7px;cursor:pointer}
.geo-legend .geo-leg input{margin:0;accent-color:var(--accent)}
.geo-legend .geo-leg .n{color:var(--faint);font-size:11px}
.geo-legend .geo-leg svg{width:16px;height:16px;flex:0 0 16px}
.geo-ctl button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.geo-jump{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0 0;font-size:12px;color:var(--muted)}
.geo-jump button{font:600 12px/1 inherit;padding:6px 10px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--accent);cursor:pointer}
.geo-jump button:hover{background:var(--line)}
.geo-jump .sep{opacity:.5}
@media (max-width:600px){.geo-side{position:relative;width:auto;max-height:none;box-shadow:none;border-radius:0;border-width:1px 0 0}.geo-side .vc-chips{max-height:300px;overflow:auto}.geo-legend{position:static;width:auto;max-height:none;box-shadow:none;border-radius:0;border-width:1px 0 0}}
.geo-side h3{margin:0 0 6px;font-size:14px}
.geo-side .vc-chips{display:flex;flex-wrap:wrap;gap:4px}
.geo-side .geo-kv{color:var(--muted);line-height:1.4}
.geo-side .geo-kv b{color:var(--ink)}
.geo-side .links{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:6px}
.geo-side .links a{color:var(--accent);text-decoration:none;font-weight:600}
.geo-note{font-size:11.5px;color:var(--muted);margin:6px 0 0;line-height:1.4}
.geo-side .chip.cand{color:var(--warn);border:1px solid var(--warn);background:transparent}
.geo-far{margin-top:10px;font-size:12px;color:var(--muted)}.geo-far summary{cursor:pointer;font-weight:600;color:var(--accent)}
"""
GEO_HTML = """    <div class="geo" id="geo">
      <h2 id="geoH" class="geo-h"></h2>
      <div class="geo-wrap">
        <div class="geo-map" id="geoMap">
          <svg id="geoSvg" xmlns="http://www.w3.org/2000/svg"></svg>
          <div class="geo-ctl"><button type="button" data-z="in" aria-label="zoom in">+</button><button type="button" data-z="out" aria-label="zoom out">−</button><button type="button" data-z="reset" aria-label="reset">⟲</button><button type="button" data-z="leg" id="geoLegBtn" aria-label="legend">i</button></div>
          <div class="geo-legend" id="geoLegend"></div>
          <div class="geo-side" id="geoSide" hidden></div>
          <div class="tip" id="geoTip"></div>
          <div class="geo-loupe" id="geoLoupe"></div>
          <div class="geo-foci" id="geoFoci"></div>
          <div class="geo-tax" id="geoTax"></div>
        </div>
      </div>
      <div class="geo-jump" id="geoJump"></div>
    </div>
"""
GEO_JS = r"""
function geoDays(n){ n=+n; if(LANG==='de') return n===1?'Tag':'Tage'; if(LANG==='cs') return n===1?'den':(n>=2&&n<5?'dny':'dní'); return n===1?'day':'days'; }
const GEOT={cs:{h:'Mapa organizací a kritických uzlů',sub:'Tečky jsou města s organizacemi radaru (velikost = počet, barva = převažující sektor); kliknutím na tečku se otevře seznam firem, kliknutím na firmu její karta. Značky jsou vrstvy z globální mapy: kritické uzly Silicon Atlas (C v kroužku = kandidát uzlu k validaci); vrstvy lze v legendě vypínat a zapínat jako na globální mapě a stopa Chips Act, pokud v zemi je. Kolečkem myši, tahem nebo tlačítky mapu přiblížíte; tlačítka pod mapou přiblíží jednotlivé klastry.',org:'organizace',orgs:'organizací',city:'město s organizacemi radaru (velikost = počet)',cn:'kritický uzel Silicon Atlas',cand:'kandidát uzlu Silicon Atlas (k validaci)',routes:'dodavatelské vazby kritických uzlů (Silicon Atlas)',rcand:'vazby kandidátů uzlů (čárkovaně, k validaci)',rin:'dodávka do',rout:'dodávka z',rdom:'vnitrostátní vazba',days:'dní',crit:'kritičnost',ccc:'kompetenční centrum Chips Act',pl:'pilotní linka Chips Act',det:'EuroCDP design enablement team',foak:'FOAK fabrika (status IPF/OEF)',sea:'klastr Silicon Europe',ipcei:'město s účastníky IPCEI',corp:'provoz mimoevropské korporace',su:'start-up',side:'Klikněte na město',sideSub:'Vpravo se zobrazí firmy a instituce ve zvoleném městě; najetím myší na značku se zobrazí popis.',sector:'sektory',hover:'klik: seznam organizací',more:'dalších',maps:'Google Maps',earth:'Google Earth',hub:'Globální mapa',atlas:'Silicon Atlas',share:'globální podíl',choke:'úzké hrdlo',cnd:'kandidát',all:'celá země',allMap:'vše na mapě',legend:'Legenda',close:'Zavřít',loupe:'klik: přiblížit',tax:'Taxonomie:',taxAll:'Vše',taxCode:'kód…',jump:'Na stránce:',kpi:'Čísla',region:'region',far:'Mimo mapu',farSub:'organizací v místech mimo zobrazenou oblast',note:'Poloha organizací = střed města podle GeoNames (ne adresa provozu); přesné body jen u kritických uzlů. Obrysy: Natural Earth. Kandidáti uzlů jsou odvozeni z datasetu radaru a čekají na validaci vlastníkem Silicon Atlas.',unpin:'klik mimo: zavřít',pin:'klik: připnout'},
 en:{h:'Map of organisations and critical nodes',sub:'Dots are cities with radar organisations (size = count, colour = dominant sector); click a dot to open the list of companies, click a company to open its card. Markers are the layers of the global map: Silicon Atlas critical nodes (C in a ring = node candidate awaiting validation); layers can be switched on and off in the legend as on the global map and the Chips Act footprint where the country has one. Zoom with the mouse wheel, by dragging or with the buttons; the buttons under the map zoom to the individual clusters.',org:'organisation',orgs:'organisations',city:'city with radar organisations (size = count)',cn:'Silicon Atlas critical node',cand:'Silicon Atlas node candidate (awaiting validation)',routes:'supply links of critical nodes (Silicon Atlas)',rcand:'links of node candidates (dashed, awaiting validation)',rin:'supply into',rout:'supply from',rdom:'domestic link',days:'days',crit:'criticality',ccc:'Chips Act competence centre',pl:'Chips Act pilot line',det:'EuroCDP design enablement team',foak:'first-of-a-kind fab (IPF/OEF status)',sea:'Silicon Europe cluster',ipcei:'city with IPCEI participants',corp:'non-EU corporation site',su:'start-up',side:'Click a city',sideSub:'The companies and institutes of the selected city appear here; hover a marker for its description.',sector:'sectors',hover:'click: list of organisations',more:'more',maps:'Google Maps',earth:'Google Earth',hub:'Global map',atlas:'Silicon Atlas',share:'global share',choke:'chokepoint',cnd:'candidate',all:'whole country',allMap:'all on the map',legend:'Legend',close:'Close',loupe:'click: zoom in',tax:'Taxonomy:',taxAll:'All',taxCode:'code…',jump:'On this page:',kpi:'Figures',region:'region',far:'Outside the map',farSub:'organisations in places beyond the mapped area',note:'Organisation positions = city centre from GeoNames (not the site address); precise points only for critical nodes. Outlines: Natural Earth. Node candidates are derived from the radar dataset and await validation by the Silicon Atlas owner.',unpin:'click elsewhere: close',pin:'click: pin'},
 de:{h:'Karte der Organisationen und kritischen Knoten',sub:'Punkte sind Städte mit Radar-Organisationen (Größe = Anzahl, Farbe = dominierender Sektor); Klick auf einen Punkt öffnet die Liste der Unternehmen, Klick auf ein Unternehmen öffnet seine Karte. Marker sind die Ebenen der globalen Karte: kritische Knoten des Silicon Atlas (C im Ring = Knotenkandidat zur Validierung); Ebenen lassen sich in der Legende wie auf der globalen Karte ein- und ausschalten und der Chips-Act-Fußabdruck, sofern vorhanden. Zoomen mit dem Mausrad, durch Ziehen oder mit den Schaltflächen; die Schaltflächen unter der Karte zoomen auf die einzelnen Cluster.',org:'Organisation',orgs:'Organisationen',city:'Stadt mit Radar-Organisationen (Größe = Anzahl)',cn:'kritischer Knoten Silicon Atlas',cand:'Knotenkandidat Silicon Atlas (zur Validierung)',routes:'Lieferbeziehungen kritischer Knoten (Silicon Atlas)',rcand:'Beziehungen der Knotenkandidaten (gestrichelt, zur Validierung)',rin:'Lieferung nach',rout:'Lieferung aus',rdom:'inländische Verbindung',days:'Tage',crit:'Kritikalität',ccc:'Chips-Act-Kompetenzzentrum',pl:'Chips-Act-Pilotlinie',det:'EuroCDP Design Enablement Team',foak:'FOAK-Fab (IPF/OEF-Status)',sea:'Silicon-Europe-Cluster',ipcei:'Stadt mit IPCEI-Teilnehmern',corp:'Standort eines Nicht-EU-Konzerns',su:'Start-up',side:'Stadt anklicken',sideSub:'Hier erscheinen die Unternehmen und Institute der gewählten Stadt; Mauszeiger auf einen Marker zeigt die Beschreibung.',sector:'Sektoren',hover:'Klick: Liste der Organisationen',more:'weitere',maps:'Google Maps',earth:'Google Earth',hub:'Globale Karte',atlas:'Silicon Atlas',share:'Weltanteil',choke:'Engpass',cnd:'Kandidat',all:'ganzes Land',allMap:'alles auf der Karte',legend:'Legende',close:'Schließen',loupe:'Klick: hineinzoomen',tax:'Taxonomie:',taxAll:'Alle',taxCode:'Code…',jump:'Auf dieser Seite:',kpi:'Zahlen',region:'Region',far:'Außerhalb der Karte',farSub:'Organisationen an Orten außerhalb des Kartenausschnitts',note:'Position der Organisationen = Stadtzentrum nach GeoNames (nicht die Standortadresse); genaue Punkte nur bei kritischen Knoten. Umrisse: Natural Earth. Knotenkandidaten sind aus dem Radar-Datensatz abgeleitet und warten auf die Validierung durch den Eigentümer des Silicon Atlas.',unpin:'Klick daneben: schließen',pin:'Klick: anheften'}};
const GLCOL={ccc:'#0B7285',pl:'#6741D9',det:'#2B8A3E',foak:'#1F2A44',sea:'#E67700',corp:'#C2255C',su:'#F08C00',cn:'#E03131',ipcei:'#1971C2'};
function geoMarker(l,r,cand,status){ const c=GLCOL[l]||'#555', x=0,y=0;
  if(l==='ccc') return `<rect class="sh" x="${-r}" y="${-r}" width="${2*r}" height="${2*r}" rx="1.5" fill="${c}"/>`;
  if(l==='pl') return `<path class="sh" d="M0,${-r*1.15} L${r*1.1},${r*0.8} L${-r*1.1},${r*0.8} Z" fill="${c}"/>`;
  if(l==='det') return `<path class="sh" d="M0,${-r*1.2} L${r*1.2},0 L0,${r*1.2} L${-r*1.2},0 Z" fill="${c}"/>`;
  if(l==='foak') return `<circle class="sh" r="${r*1.15}" fill="${c}"/><text y="${r*0.08}" text-anchor="middle" dominant-baseline="central" font-size="${(r*1.75).toFixed(1)}" font-weight="800" font-family="Inter,Arial,sans-serif" fill="#fff" style="pointer-events:none">1</text>`;
  if(l==='cn'&&cand) return `<circle class="sh" r="${r*1.3}" fill="#fff" stroke="${c}" stroke-width="${(r*0.3).toFixed(2)}"/><text y="${r*0.1}" text-anchor="middle" dominant-baseline="central" font-size="${(r*1.7).toFixed(1)}" font-weight="800" font-family="Inter,Arial,sans-serif" fill="${c}" style="pointer-events:none">C</text>`;   // candidate node = red ring, white fill, C
  if(l==='cn') return `<circle class="sh" r="${r*1.3}" fill="${c}"/><circle r="${r*0.75}" fill="none" stroke="#fff" stroke-width="${(r*0.28).toFixed(2)}" style="pointer-events:none"/><circle r="${r*0.28}" fill="#fff" style="pointer-events:none"/>`;
  if(l==='cap'){ const col=CAPC[(arguments[3]||'announced')]||'#4C6EF5'; const nf=arguments[4]; return `<rect class="sh" x="${-r}" y="${-r}" width="${2*r}" height="${2*r}" rx="2" fill="${col}" transform="rotate(45)"/>${nf>1?`<text x="0" y="3.2" text-anchor="middle" font-size="8" font-weight="700" fill="#fff" style="pointer-events:none">${nf}</text>`:''}`; }   // new capacity = tilted square in status colour
  if(l==='ipcei'){ const R=r*1.35,q=r*0.62; return `<path class="sh" d="M0,${-R} L${R},0 L0,${R} L${-R},0 Z" fill="${c}"/><path d="M0,${-q} L${q},0 L0,${q} L${-q},0 Z" fill="none" stroke="#fff" stroke-width="${(r*0.26).toFixed(2)}" style="pointer-events:none"/>`; }
  if(l==='corp'){ const h=r*1.15,w=r; return `<path class="sh" d="M${-w/2},${-h} L${w/2},${-h} L${w},0 L${w/2},${h} L${-w/2},${h} L${-w},0 Z" fill="${c}"/>`; }
  if(l==='su'){ const R=r*1.3,q=r*0.55; let d=''; for(let i=0;i<10;i++){ const a=-Math.PI/2+i*Math.PI/5, rr=i%2?q:R; d+=(i?'L':'M')+(rr*Math.cos(a)).toFixed(1)+','+(rr*Math.sin(a)).toFixed(1);} return `<path class="sh" d="${d}Z" fill="${c}"/>`; }
  return `<circle class="sh" r="${r*0.95}" fill="${c}"/>`; }
const GEO=D.geo||null; let GZ=null, GSEL=null, GPIN=null, GFOCUS=null, GCL=[];
const GLAY={cities:true,cn:true,cand:true,ccc:true,pl:true,det:true,foak:true,sea:true,ipcei:false,corp:false,su:false,routes:true,rcand:false,cap:true};   // cap = new capacity (announced/construction/ramp) from facilities.json   // rcand = routes of candidate nodes (off by default: dense)   // same defaults as the hub map; cand = Atlas node candidates
const PRIO={cn:0,foak:1,ccc:2,pl:3,det:4,sea:5,ipcei:6,corp:7,su:8,cand:9,cap:10};
function geoCapPois(){ const F=D.facilities; if(!F||!F.facilities) return []; const byCity={}; GEO.cities.forEach(c=>byCity[c.name.toLowerCase()]=c); const out=[];
  const S=GEO.sites||{};   // approximate site positions (industrial park / campus from the public address) – otherwise the city centre
  F.facilities.filter(f=>['announced','construction','ramp'].includes(f.status)).forEach(f=>{ const cn=(f.city||'').replace(/\s*\([A-Z]{2}\)$/,'').split('(')[0].trim().toLowerCase(); const c=byCity[cn]; const st=S[f.id]; if(!c&&!st) return; const m=memById[f.id];
    out.push({l:'cap',id:'cap-'+f.id,n:(m?m.short:f.name),nc:(m?m.short:f.name),host:f.text||'',hostc:f.text||'',city:c?c.name:(f.city||'').replace(/\s*\([A-Z]{2}\)$/,''),lat:st?st.lat:c.lat,lon:st?st.lon:c.lon,x:st?st.x:c.x,y:st?st.y:c.y,place:st?st.place:'',conf:st?st.conf:'',u:f.src||(m&&m.url)||'',cand:false,status:f.status,date:f.date,go:m?m.id:null,tech:f.tech||[]}); });
  return out; }
// capacity markers merge per zoom: facilities whose positions fall within 14 screen px of each other become one diamond with a count (the tooltip lists them)
function geoCapCluster(s){ const caps=GEO._caps||[]; const ORD={announced:0,construction:1,ramp:2,production:3}; const groups=[];
  caps.forEach(o=>{ const g=groups.find(g=>Math.hypot(g.x-o.x,g.y-o.y)/s<14); if(g){ g.items.push(o); } else groups.push({x:o.x,y:o.y,items:[o]}); });
  return groups.map(g=>{ const a=g.items; if(a.length===1) return a[0]; a.sort((x,y)=>(ORD[y.status]||0)-(ORD[x.status]||0)||String(x.date||'').localeCompare(String(y.date||''))); const top=a[0];
    const places=[...new Set(a.map(o=>(o.place||'').split(',')[0]).filter(Boolean))], cities=[...new Set(a.map(o=>o.city).filter(Boolean))]; const onePlace=places.length===1&&a.every(o=>o.place); const nm=onePlace?places[0]:(cities.length===1?cities[0]:cities.slice(0,2).join(' · ')+(cities.length>2?' …':''));
    return {...top,id:'cap-grp-'+nm,n:nm,nc:nm,host:'',hostc:'',go:null,u:'',place:onePlace?top.place:'',items:a,nf:a.length}; }); }
const CAPC={production:'#2B8A3E',ramp:'#74B816',construction:'#E67700',announced:'#4C6EF5'};
const layOf=p=>p.cand?'cand':p.l;
const gmapsQ=q=>'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(q);
const gearthQ=q=>'https://earth.google.com/web/search/'+encodeURIComponent(q)+'/';
const gearthLL=(lat,lon,alt,q)=>`https://earth.google.com/web/@${lat},${lon},${alt}a,${alt*3}d,35y,0h,0t,0r`;
const geoR=n=>4+2.6*Math.sqrt(n);
const GFILT={stage:null,code:null};   // taxonomy filter: stage group (MAPG id) or a single code
function geoIdOk(id){ const m=memById[id]; if(!m) return false; if(GFILT.code) return GFILT.code==='2.4'?String(m.code).startsWith('2.4'):m.code===GFILT.code; if(GFILT.stage){ const g=(typeof MAPG!=='undefined'?MAPG:[]).find(x=>x.id===GFILT.stage); return !!g&&g.codes.includes(m.code); } return true; }
let GCITIES=null, GCKEY='';
function geoCities(){ const key=(GFILT.stage||'')+'|'+(GFILT.code||''); if(GCITIES&&GCKEY===key) return GCITIES; GCKEY=key; GCITIES=(!GFILT.stage&&!GFILT.code)?GEO.cities:GEO.cities.map(c=>{ const ids=c.ids.filter(geoIdOk); return ids.length?{...c,ids,n:ids.length}:null; }).filter(Boolean); return GCITIES; }
function geoClusterAt(s){   // cities whose dots overlap at the current zoom merge into the larger one; they separate when zooming in
  const out=[]; geoCities().forEach(c=>{ const x=c.x/s,y=c.y/s; const g=out.find(o=>Math.hypot(o.sx-x,o.sy-y)<(geoR(o.n)+geoR(c.n))*0.85); if(g){ g.n+=c.n; g.ids.push(...c.ids); g.m.push(c); } else out.push({key:c.name,name:c.name,x:c.x,y:c.y,sx:x,sy:y,lat:c.lat,lon:c.lon,n:c.n,ids:[...c.ids],m:[c]}); });
  out.forEach(o=>{ o.key=o.m.map(c=>c.name).join('|'); }); return out; }
function geoClusters(){ return geoClusterAt(GEO.W/420).filter(g=>g.n>=2||geoCities().length<=3).sort((a,b)=>b.n-a.n).slice(0,6); }   // clusters as seen on a ~420 px wide map
function geoBoxFor(pts){ let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity; pts.forEach(p=>{x0=Math.min(x0,p.x);y0=Math.min(y0,p.y);x1=Math.max(x1,p.x);y1=Math.max(y1,p.y)});
  const asp=1/geoAsp(); let w=Math.max((x1-x0)*1.6, 60*asp), h=Math.max((y1-y0)*1.6, 60); if(w/h<asp) w=h*asp; else h=w/asp; w=Math.max(w,GEO.W*0.12); h=w/asp; return {x:(x0+x1)/2-w/2,y:(y0+y1)/2-h/2,w,h}; }
function geoSecOf(ids){ const cnt={}; ids.forEach(id=>{ const m=memById[id]; if(m) cnt[m.s]=(cnt[m.s]||0)+1; }); return Object.entries(cnt).sort((a,b)=>b[1]-a[1]); }
function geoSegLabel(sid){ const sg=(D.segments||[]).find(x=>x.id===sid); return sg?String(L({cs:sg.cs,en:sg.en,de:sg.de})):sid; }
function geoAsp(){ const b=$('geoSvg').getBoundingClientRect(); return b.width>0&&b.height>0?b.height/b.width:GEO.H/GEO.W; }
function geoApply(){ const svg=$('geoSvg'); if(!svg||!GZ) return; const asp=geoAsp(); const cy=GZ.y+GZ.h/2; GZ.h=GZ.w*asp; GZ.y=cy-GZ.h/2; svg.setAttribute('viewBox',`${GZ.x.toFixed(1)} ${GZ.y.toFixed(1)} ${GZ.w.toFixed(1)} ${GZ.h.toFixed(1)}`); const bw=svg.getBoundingClientRect().width||GEO.W; const s=GZ.w/bw; geoDraw(s); geoLabels(s); }   // s = map units per CSS pixel: markers and labels keep their screen size
function geoDraw(s){ const svg=$('geoSvg'); const t=GEOT[LANG]||GEOT.en; GCL=geoClusterAt(s); if(GSEL&&!GCL.some(c=>c.key===GSEL)) { const sel=GCL.find(c=>c.key.split('|').includes(GSEL.split('|')[0])); GSEL=sel?sel.key:null; }
  const dom=ids=>{ const x=geoSecOf(ids); return x.length?`var(--seg-${x[0][0]})`:'var(--accent)'; };
  const gc=svg.querySelector('g.cities'); gc.innerHTML=!GLAY.cities?'':GCL.map((c,i)=>{ const r=geoR(c.n); return `<g class="cty${GSEL===c.key?' sel':''}" data-i="${i}" data-x="${c.x}" data-y="${c.y}" data-r="${r.toFixed(1)}" data-n="${c.n}" transform="translate(${c.x} ${c.y}) scale(${s.toFixed(4)})"><circle class="d" r="${r.toFixed(1)}" style="fill:${dom(c.ids)}"/>${c.n>1?`<text class="cnt">${c.n}</text>`:''}<text class="lb" x="${(r+3).toFixed(1)}" y="4">${esc(c.name)}${c.m.length>1?` +${c.m.length-1}`:''}</text></g>`; }).join('');
  if(!GEO._base){ GEO._base=GEO.pois.slice(); GEO._caps=geoCapPois(); } GEO.pois=GEO._base.concat(geoCapCluster(s));   // capacity diamonds merge and split with the zoom
  const taken={}; const gp=svg.querySelector('g.pois'); const order=GEO.pois.map((p,i)=>({p,i})).filter(o=>GLAY[layOf(o.p)]!==false).sort((a,b)=>(PRIO[layOf(a.p)]??5)-(PRIO[layOf(b.p)]??5));   // priority layers take the first slot
  const placed=order.map(({p,i})=>{ let ox=0,oy=0; const near=GLAY.cities?GCL.map(c=>({c,d:Math.hypot(c.x-p.x,c.y-p.y)/s})).sort((a,b)=>a.d-b.d)[0]:null; if(near&&near.d<geoR(near.c.n)+8){ const r=geoR(near.c.n); ox=r+8; oy=-Math.min(r*0.6,8); } const key=Math.round(p.x/s/8)+':'+Math.round(p.y/s/8); const k=taken[key]=(taken[key]||0)+1;
    if(k>1){ const rr=(near&&near.d<geoR(near.c.n)+8)?geoR(near.c.n)+10:0; const ring=Math.floor((k-2)/5), slot=(k-2)%5; const ang=(-70+slot*35)*Math.PI/180; const rad=(rr||6)+8+13*ring; ox=Math.cos(ang)*rad; oy=Math.sin(ang)*rad; }   // 2nd … n-th marker: arc on the right of the dot, 5 per ring
    return {p,i,ox,oy,rd:(near&&near.d<geoR(near.c.n)+8)?geoR(near.c.n):0}; });
  placed.forEach((m,j)=>{ const sx=()=>m.p.x/s+m.ox, sy=()=>m.p.y/s+m.oy; let guard=0; while(guard++<12&&placed.slice(0,j).some(o=>Math.hypot(o.p.x/s+o.ox-sx(),o.p.y/s+o.oy-sy())<15)){ const a=Math.atan2(m.oy,m.ox||1)+0.5; const rad=Math.hypot(m.ox,m.oy)+6; m.ox=Math.cos(a)*rad; m.oy=Math.sin(a)*rad; } });   // markers never overlap each other on screen; priority layer stays first
  gp.innerHTML=placed.slice().reverse().map(({p,i,ox,oy,rd})=>{ const len=Math.hypot(ox,oy), far=len>rd+14, k=far?(len-rd-1)/len:0; return `<g class="poi${p.cand?' cand':''}" data-p="${i}" data-x="${p.x}" data-y="${p.y}" data-ox="${ox.toFixed(1)}" data-oy="${oy.toFixed(1)}" transform="translate(${p.x} ${p.y}) scale(${s.toFixed(4)}) translate(${ox.toFixed(1)} ${oy.toFixed(1)})">${far?`<line x1="0" y1="0" x2="${(-ox*k).toFixed(1)}" y2="${(-oy*k).toFixed(1)}" stroke-width="1.2" style="stroke:var(--muted);pointer-events:none"/>`:''}${geoMarker(p.l,p.nf>1?7:5.5,p.cand,p.status,p.nf)}</g>`; }).join('');   // a thin leader ties a marker pushed away from its city back to the dot   // drawn last = on top: critical nodes
  geoRoutes(s); geoBind(); }
const RCOL={'kritická':'#E03131','vysoká':'#E67700','střední':'#868E96'};
function geoRoutes(s){ const svg=$('geoSvg'); const g=svg.querySelector('g.routes'); if(!g) return; const R=(GEO.routes||[]).filter(r=>GLAY.routes&&(r.cand?GLAY.rcand&&GLAY.cand!==false:GLAY.cn!==false)); if(!R.length){ g.innerHTML=''; return; }
  const pos={}; svg.querySelectorAll('g.poi').forEach(el=>{ const p=GEO.pois[+el.dataset.p]; if(p.l==='cn') pos[p.nid]=[+el.dataset.x+(+el.dataset.ox)*s,+el.dataset.y+(+el.dataset.oy)*s]; });   // node marker positions (map units)
  const X0=GZ.x+28*s, Y0=GZ.y+28*s, X1=GZ.x+GZ.w-28*s, Y1=GZ.y+GZ.h-28*s; const used=[];
  const edge=(ax,ay,bx,by)=>{ const dx=bx-ax, dy=by-ay; let tmin=1; [[X0,'x'],[X1,'x'],[Y0,'y'],[Y1,'y']].forEach(([v,k])=>{ const d=k==='x'?dx:dy; if(Math.abs(d)<1e-9) return; const tt=((k==='x'?v-ax:v-ay))/d; if(tt>0&&tt<tmin){ const ox=ax+dx*tt, oy=ay+dy*tt; if(ox>=X0-1&&ox<=X1+1&&oy>=Y0-1&&oy<=Y1+1) tmin=tt; } }); return [ax+dx*tmin, ay+dy*tmin, tmin<1]; };
  g.innerHTML=R.map((r,i)=>{ const d=pos[r.dom]; if(!d) return ''; let ex,ey,clipped=false, lab='';
    if(r.dir==='dom'){ const o=pos[r.dir==='dom'?(r.dom===r.from?r.to:r.from):null]; if(!o) return ''; [ex,ey]=o; }
    else { const fx=r.dir==='in'?r.fx:r.tx, fy=r.dir==='in'?r.fy:r.ty; [ex,ey,clipped]=edge(d[0],d[1],fx,fy); lab=(r.ext&&r.ext.city)||''; }
    if(clipped&&Math.hypot(ex-d[0],ey-d[1])<90*s) lab='';   // exit point right next to the node: the label would cover the cluster – tooltip still names the route
    let k=0; if(clipped){ while(used.some(u=>Math.abs(u[0]-ex)<110*s&&Math.abs(u[1]-ey)<13*s)&&k++<12){ ey+=14*s; if(ey>Y1){ ey=Y0+6*s; ex+=120*s; } } } else { while(used.some(u=>Math.hypot(u[0]-ex,u[1]-ey)<14*s)&&k++<8){ const ang=Math.atan2(ey-d[1],ex-d[0])+0.12; const len=Math.hypot(ex-d[0],ey-d[1])*0.96; ex=d[0]+Math.cos(ang)*len; ey=d[1]+Math.sin(ang)*len; } } used.push([ex,ey]);   // clipped ends stack down the edge so labels never overlap
    const mx=(d[0]+ex)/2, my=(d[1]+ey)/2, nx=-(ey-d[1]), ny=(ex-d[0]); const L=Math.hypot(nx,ny)||1; const cx=mx+nx/L*Math.min(18*s,L*0.12), cy=my+ny/L*Math.min(18*s,L*0.12);
    const a=r.dir==='in'?`M${ex.toFixed(1)},${ey.toFixed(1)} Q${cx.toFixed(1)},${cy.toFixed(1)} ${d[0].toFixed(1)},${d[1].toFixed(1)}`:`M${d[0].toFixed(1)},${d[1].toFixed(1)} Q${cx.toFixed(1)},${cy.toFixed(1)} ${ex.toFixed(1)},${ey.toFixed(1)}`;
    const col=RCOL[r.crit]||'#868E96'; const inward=ex<GZ.x+GZ.w/2; const anchor=clipped?(inward?'start':'end'):(ex>d[0]?'start':'end'); const lx=ex+(anchor==='start'?7:-7)*s, ly=clipped?(ey<GZ.y+GZ.h/2?ey+12*s:ey-6*s):ey+4*s;   // labels of clipped routes point inward
    const hx=r.dir==='in'?d[0]:ex, hy=r.dir==='in'?d[1]:ey; const ang=Math.atan2(hy-cy,hx-cx)*180/Math.PI;   // arrowhead in screen pixels at the head end
    return `<g class="rt${r.cand?' cand':''}" data-r="${i}"><path class="hit" d="${a}"/><path class="ln" d="${a}" stroke="${col}" stroke-width="${r.crit==='kritická'?2.2:1.6}" opacity="${r.cand?0.75:0.9}"/><path d="M-9,-4 L0,0 L-9,4 Z" fill="${col}" opacity="${r.cand?0.75:0.9}" transform="translate(${hx.toFixed(1)} ${hy.toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${s.toFixed(4)})" style="pointer-events:none"/>${lab?`<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="${anchor}" transform="translate(${lx.toFixed(1)} ${ly.toFixed(1)}) scale(${s.toFixed(4)}) translate(${(-lx).toFixed(1)} ${(-ly).toFixed(1)})">${esc(lab)}${r.days?` <tspan class="d">${esc(String(r.days))} ${esc(geoDays(r.days))}</tspan>`:''}</text>`:''}</g>`; }).join('');
  g.querySelectorAll('g.rt').forEach(el=>{ const r=R[+el.dataset.r]; const tip=$('geoTip'), map=$('geoMap'); const place=ev=>{ const b=map.getBoundingClientRect(); let x=ev.clientX-b.left+14, y=ev.clientY-b.top+12; tip.style.display='block'; const tw=tip.offsetWidth, th=tip.offsetHeight; if(x+tw>b.width-6) x=Math.max(6,ev.clientX-b.left-tw-14); if(y+th>b.height-6) y=Math.max(6,b.height-th-6); tip.style.left=x+'px'; tip.style.top=y+'px'; };
    el.addEventListener('pointerenter',ev=>{ if(GPIN) return; tip.innerHTML=geoTipRoute(r); place(ev); }); el.addEventListener('pointermove',ev=>{ if(!GPIN) place(ev); }); el.addEventListener('pointerleave',()=>{ if(!GPIN){ tip.style.display='none'; } }); }); }
function geoTipRoute(r){ const t=GEOT[LANG]||GEOT.en; const cargo=r.cargo?(r.cargo[LANG]||r.cargo.en||r.cargo.cs):''; const n=id=>{ const p=GEO.pois.find(p=>p.nid===id); return p?(LANG==='cs'&&p.nc?p.nc:p.n):id; };
  const who=r.dir==='dom'?`${esc(n(r.from))} → ${esc(n(r.to))}`:(r.dir==='in'?`${esc(r.ext.city)} (${esc(r.ext.country||r.ext.a2||'')}) → ${esc(n(r.dom))}`:`${esc(n(r.dom))} → ${esc(r.ext.city)} (${esc(r.ext.country||r.ext.a2||'')})`);
  return `<b>${esc(cargo)}${r.cand?` <span class="chip cand" style="font-size:10px;padding:1px 5px;margin-left:4px">${esc(t.cnd)}</span>`:''}</b><span class="m">${esc(r.dir==='in'?t.rin:r.dir==='out'?t.rout:t.rdom)}</span><div>${who}</div><div class="m">${esc(t.crit)}: ${esc(r.crit||'–')}${r.days?` · ${esc(String(r.days))} ${esc(geoDays(r.days))}`:''}${r.phase?` · ${esc(r.phase)}`:''}</div>${D.meta.hub?`<div class="links"><a href="${esc(D.meta.hub)}#tab=nodes" target="_blank" rel="noopener">${esc(t.hub)} ↗</a></div>`:''}`; }
function geoLabels(s,svg,Z){ svg=svg||$('geoSvg'); Z=Z||GZ; const boxes=[]; const cv=document.createElement('canvas').getContext('2d'); cv.font='600 11px Inter,system-ui,sans-serif';
  const items=[...svg.querySelectorAll('g.cty')].map(g=>({g,x:+g.dataset.x/s,y:+g.dataset.y/s,r:+g.dataset.r,n:+g.dataset.n})).sort((a,b)=>b.n-a.n);
  items.forEach(it=>boxes.push({x0:it.x-it.r,y0:it.y-it.r,x1:it.x+it.r,y1:it.y+it.r}));
  svg.querySelectorAll('g.poi').forEach(g=>{ const x=+g.dataset.x/s+(+g.dataset.ox||0),y=+g.dataset.y/s+(+g.dataset.oy||0); boxes.push({x0:x-9,y0:y-9,x1:x+9,y1:y+9}); });
  const vis={x0:Z.x/s,y0:Z.y/s,x1:(Z.x+Z.w)/s,y1:(Z.y+Z.h)/s};
  items.forEach(it=>{ const t=it.g.querySelector('text.lb'); if(!t) return; const w=cv.measureText(t.textContent).width+4, h=13; const r=it.r+3;
    const cand=[[r,4,'start'],[-r,4,'end'],[0,-r-3,'middle'],[0,r+11,'middle']]; let ok=null;
    for(const [dx,dy,an] of cand){ const bx=an==='start'?it.x+dx:an==='end'?it.x+dx-w:it.x-w/2, by=it.y+dy-h+3; const b={x0:bx,y0:by,x1:bx+w,y1:by+h};
      if(b.x0<vis.x0||b.x1>vis.x1||b.y0<vis.y0||b.y1>vis.y1) continue;
      if(!boxes.some(o=>!(b.x1<o.x0||b.x0>o.x1||b.y1<o.y0||b.y0>o.y1))){ ok=[dx,dy,an,b]; break; } }
    if(ok){ t.setAttribute('x',ok[0]); t.setAttribute('y',ok[1]); t.setAttribute('text-anchor',ok[2]); t.style.display=''; boxes.push(ok[3]); } else t.style.display='none'; }); }
function geoZoomBy(f,cx,cy){ geoLoupeHide(); const nw=Math.min(GEO.W*1.4,Math.max(GEO.W*0.03,GZ.w/f)); const k=nw/GZ.w; cx=cx==null?GZ.x+GZ.w/2:cx; cy=cy==null?GZ.y+GZ.h/2:cy; GZ={x:cx-(cx-GZ.x)*k,y:cy-(cy-GZ.y)*k,w:nw,h:GZ.h*k}; GFOCUS=null; geoFoci(); geoApply(); }
function geoReset(){ const asp=geoAsp(); const w=Math.max(GEO.W, GEO.H/asp); GZ={x:(GEO.W-w)/2,y:(GEO.H-w*asp)/2,w:w,h:w*asp}; GFOCUS=null; geoFoci(); geoApply(); }
function geoFoci(){ const el=$('geoFoci'); if(!el) return; const t=GEOT[LANG]||GEOT.en; const cl=geoClusters(); if(cl.length<2){ el.innerHTML=''; return; }
  const regName=GEO.isState?(GEO.country.n||t.region):t.all;
  el.innerHTML=`<button type="button" data-f="all" class="${GFOCUS===null?'on':''}">${esc(regName)}</button>`+(GEO.isState?`<button type="button" data-f="map" class="${GFOCUS==='map'?'on':''}">${esc(t.allMap)} <span style="opacity:.7">${geoCities().reduce((a,c)=>a+c.n,0)}</span></button>`:'')+cl.map((c,i)=>`<button type="button" data-f="${i}" class="${GFOCUS===i?'on':''}">${esc(c.m.length>1?c.name+' +'+(c.m.length-1):c.name)} <span style="opacity:.7">${c.n}</span></button>`).join('');
  el.querySelectorAll('button').forEach(b=>b.onclick=()=>{ if(b.dataset.f==='all'){ geoReset(); return; } if(b.dataset.f==='map'){ GZ=geoBoxFor(geoCities()); GZ.w*=0.8; GZ.h*=0.8; GZ.x+=GZ.w*0.125; GZ.y+=GZ.h*0.125; GFOCUS='map'; geoFoci(); geoApply(); return; } const c=cl[+b.dataset.f]; GZ=geoBoxFor(c.m); GFOCUS=+b.dataset.f; geoFoci(); geoApply(); }); }
function geoTipCity(c){ const t=GEOT[LANG]||GEOT.en; const names=c.ids.map(id=>memById[id]).filter(Boolean).sort((a,b)=>ringOf(a.id)-ringOf(b.id)||a.short.localeCompare(b.short)); const sec=geoSecOf(c.ids).slice(0,3).map(([s,n])=>`<span style="color:var(--seg-${esc(s)})">●</span> ${esc(geoSegLabel(s))} ${n}`).join(' · ');
  return `<b>${esc(c.m.map(x=>x.name).join(' · '))}</b><span class="m">${c.n} ${esc(c.n===1?t.org:t.orgs)}</span><div>${names.slice(0,6).map(m=>esc(m.short)).join(', ')}${names.length>6?` +${names.length-6} ${esc(t.more)}`:''}</div><div class="m" style="margin-top:4px">${sec}</div><div class="act">${esc(t.hover)}</div>`; }
function geoTipPoi(p,pinned){ const t=GEOT[LANG]||GEOT.en; const n=LANG==='cs'&&p.nc?p.nc:p.n, host=LANG==='cs'&&p.hostc?p.hostc:p.host, choke=LANG==='cs'&&p.chokec?p.chokec:p.choke;
  const placeLine=p=>p.place?`<div class="m">${esc(p.place)} · ${esc(({cs:'poloha ≈ areál podle veřejné adresy',en:'position ≈ site from the public address',de:'Lage ≈ Gelände laut öffentlicher Adresse'})[LANG]||'position ≈ site from the public address')}</div>`:'';
  if(p.l==='cap'&&p.items){ const ct=CAPT[LANG]||CAPT.en; const col=st=>CAPC[st]||'#4C6EF5';
    return `<b>${esc(p.n)} <span class="m" style="display:inline">${p.items.length} × ${esc(ct.map.split(' (')[0])}</span></b>${placeLine(p)}${p.items.slice(0,8).map(f=>`<div><span style="display:inline-block;width:8px;height:8px;background:${col(f.status)};transform:rotate(45deg);margin-right:6px"></span>${f.go?`<a href="#" data-act="go" data-go="${esc(f.go)}">${esc(f.n)}</a>`:esc(f.n)} <span class="m" style="display:inline">· ${esc(ct.st[f.status]||f.status)}${f.date?' · '+esc(f.date):''}</span>${f.u?` <a href="${esc(f.u)}" target="_blank" rel="noopener">↗</a>`:''}</div>`).join('')}${p.items.length>8?`<div class="m">+${p.items.length-8}</div>`:''}<div class="act">${esc(pinned?t.unpin:t.pin)}</div>`; }
  if(p.l==='cap'){ const ct=CAPT[LANG]||CAPT.en; const links=[]; if(p.place){ links.push(`<a href="${gmapsQ(p.lat+','+p.lon)}" target="_blank" rel="noopener">${esc(t.maps)} ↗</a>`,`<a href="${gearthLL(p.lat,p.lon,2500,p.place)}" target="_blank" rel="noopener">${esc(t.earth)} ↗</a>`); } if(p.go) links.push(`<a href="#" data-act="go" data-go="${esc(p.go)}">${esc(({cs:'karta organizace',en:'organisation card',de:'Organisationskarte'})[LANG]||'card')} ↗</a>`); if(p.u) links.push(`<a href="${esc(p.u)}" target="_blank" rel="noopener">${esc(t.maps==='Google Maps'?({cs:'zdroj',en:'source',de:'Quelle'})[LANG]||'source':'source')} ↗</a>`);
    return `<b>${esc(n)}</b><span class="m">${esc(ct.st[p.status]||p.status)}${p.date?' · '+esc(p.date):''} · ${esc(p.city||'')}</span>${placeLine(p)}${host?`<div>${esc(host)}</div>`:''}${p.tech&&p.tech.length?`<div class="m">${esc(p.tech.join(' · '))}</div>`:''}<div class="links">${links.join('')}</div><div class="act">${esc(pinned?t.unpin:t.pin)}</div>`; }
  const links=[]; if(p.u&&!/claude\.ai/.test(p.u)) links.push(`<a href="${esc(p.u)}" target="_blank" rel="noopener">${esc(p.l==='cn'?t.atlas:'Web')} ↗</a>`);
  links.push(`<a href="${p.l==='cn'?gmapsQ(p.lat+','+p.lon):gmapsQ(p.n+', '+p.city)}" target="_blank" rel="noopener">${esc(t.maps)} ↗</a>`,`<a href="${p.l==='cn'?gearthLL(p.lat,p.lon,4000,p.city):gearthQ(p.n+', '+p.city)}" target="_blank" rel="noopener">${esc(t.earth)} ↗</a>`);
  if(D.meta.hub) links.push(`<a href="${esc(D.meta.hub)}${p.l==='cn'?'#tab=nodes':''}" target="_blank" rel="noopener">${esc(t.hub)} ↗</a>`);
  return `<b>${esc(n)}${p.cand?` <span class="chip cand" style="font-size:10px;padding:1px 5px;margin-left:4px">${esc(t.cnd)}</span>`:''}</b><span class="m">${esc(t[p.l]||p.l)} · ${esc(p.city||'')}</span>${host?`<div>${esc(host)}</div>`:''}${choke?`<div class="m">${esc(t.choke)}: ${esc(choke)}</div>`:''}${p.share!=null?`<div class="m">${esc(t.share)}: ${esc(String(p.share))} %</div>`:''}<div class="links">${links.join('')}</div><div class="act">${esc(pinned?t.unpin:t.pin)}</div>`; }
function geoLegendHtml(){ const t=GEOT[LANG]||GEOT.en; const present=new Set(GEO.pois.map(p=>layOf(p)));
  const row=(l,sym,label,n)=>`<label><input type="checkbox" data-lay="${l}"${GLAY[l]!==false?' checked':''}><svg viewBox="0 0 16 16">${sym}</svg>${esc(label)}${n!=null?` <span class="n">${n}</span>`:''}</label>`;
  const leg=[row('cities',`<circle cx="8" cy="8" r="6" style="fill:var(--accent)" stroke="#fff" stroke-width="1.5"/>`,t.city,geoCities().reduce((a,c)=>a+c.n,0))]
   .concat(['cn','cand','ccc','pl','det','foak','sea','ipcei','corp','su'].filter(l=>present.has(l)).map(l=>row(l,`<g transform="translate(8 8)">${geoMarker(l==='cand'?'cn':l,4.5,l==='cand')}</g>`,t[l],GEO.pois.filter(p=>layOf(p)===l).length)))
   .concat((GEO._caps||[]).length?[row('cap',`<g transform="translate(8 8)">${geoMarker('cap',4.5,false,'construction')}</g>`,(CAPT[LANG]||CAPT.en).map,(GEO._caps||[]).length)+`<div class="geo-capkey">${['announced','construction','ramp','production'].filter(st=>(GEO._caps||[]).some(f=>f.status===st)).map(st=>`<span><svg viewBox="0 0 16 16"><g transform="translate(8 8)">${geoMarker('cap',4.5,false,st)}</g></svg>${esc(((CAPT[LANG]||CAPT.en).st||{})[st]||st)}</span>`).join('')}<span>${esc(({cs:'číslo = počet provozů v místě (při přiblížení se rozdělí)',en:'number = facilities at the spot (they split when zooming in)',de:'Zahl = Standorte am Ort (beim Hineinzoomen getrennt)'})[LANG]||'number = facilities in the city')}</span></div>`]:[])
   .concat((GEO.routes||[]).some(r=>!r.cand)?[row('routes',`<path d="M1,12 Q8,2 15,8" fill="none" stroke="#E03131" stroke-width="1.8"/>`,t.routes,GEO.routes.filter(r=>!r.cand).length)]:[])
   .concat((GEO.routes||[]).some(r=>r.cand)?[row('rcand',`<path d="M1,12 Q8,2 15,8" fill="none" stroke="#E67700" stroke-width="1.8" stroke-dasharray="3 2"/>`,t.rcand,GEO.routes.filter(r=>r.cand).length)]:[]);
  const far=(GEO.far||[]); const farH=far.length?`<details class="geo-far"><summary>${esc(t.far)}: ${far.reduce((a,f)=>a+f.n,0)} ${esc(t.farSub)}</summary><div class="vc-chips" style="margin-top:6px">${far.slice().sort((a,b)=>b.n-a.n||a.name.localeCompare(b.name)).map(f=>`<button type="button" class="vc-stbtn" style="padding:4px 8px;font-size:11.5px" data-far="far:${esc(f.cc+'|'+f.name)}">${esc(f.name)} <span class="n">${f.cc} · ${f.n}</span></button>`).join('')}</div></details>`:'';
  return `<h3>${esc(t.h)}</h3><div class="geo-leg">${leg.join('')}</div><p>${esc(t.sub)}</p><p>${esc(t.note)}</p>${farH}`; }
function geoSide(){ const el=$('geoSide'); if(!el) return; const t=GEOT[LANG]||GEOT.en;
  const farSel=GSEL&&GSEL.startsWith('far:')?(GEO.far||[]).find(f=>'far:'+f.cc+'|'+f.name===GSEL):null; const c=farSel?{...farSel,m:[farSel],key:GSEL,lat:null}:(GSEL?GCL.find(x=>x.key===GSEL):null);
  const far=(GEO.far||[]); const farH=far.length?`<details class="geo-far"${GSEL&&GSEL.startsWith('far:')?' open':''}><summary>${esc(t.far)}: ${far.reduce((a,f)=>a+f.n,0)} ${esc(t.farSub)}</summary><div class="vc-chips" style="margin-top:6px">${far.slice().sort((a,b)=>b.n-a.n||a.name.localeCompare(b.name)).map(f=>`<button type="button" class="vc-stbtn${GSEL==='far:'+f.cc+'|'+f.name?' on':''}" style="padding:4px 8px;font-size:11.5px" data-far="far:${esc(f.cc+'|'+f.name)}">${esc(f.name)} <span class="n">${f.cc} · ${f.n}</span></button>`).join('')}</div></details>`:'';
  if(!c){ el.hidden=true; el.innerHTML=''; return; }
  const ms=c.ids.map(id=>memById[id]).filter(Boolean).sort((a,b)=>ringOf(a.id)-ringOf(b.id)||a.short.localeCompare(b.short));
  el.hidden=false; el.innerHTML=`<button type="button" class="geo-x" aria-label="${esc(t.close)}" data-x="1">×</button><h3 style="padding-right:26px">${esc(c.m.map(x=>x.name).join(' · '))} <span style="color:var(--muted);font-weight:500">${c.n}</span></h3><div class="vc-chips">${ms.map(m=>`<button class="vc-chip r${ringOf(m.id)}" data-go="${esc(m.id)}" title="${esc(m.n)} · ${esc(m.city)}" style="--c:var(--seg-${esc(m.s)})"><span class="d"></span>${esc(m.short)}</button>`).join('')}</div><div class="links"><a href="${gmapsQ(c.name+(c.cc?', '+c.cc:''))}" target="_blank" rel="noopener">${esc(t.maps)} ↗</a>${c.lat!=null?`<a href="${gearthLL(c.lat,c.lon,12000,c.name)}" target="_blank" rel="noopener">${esc(t.earth)} ↗</a>`:''}</div>${farH}`;
  el.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>goMember(b.dataset.go));
  el.querySelector('[data-x]').onclick=()=>{ GSEL=null; $('geoSvg').querySelectorAll('g.cty').forEach(x=>x.classList.remove('sel')); geoSide(); };
  el.querySelectorAll('[data-far]').forEach(b=>b.onclick=()=>{ GSEL=(GSEL===b.dataset.far)?null:b.dataset.far; $('geoSvg').querySelectorAll('g.cty').forEach(x=>x.classList.remove('sel')); geoSide(); }); }
function geoTax(){ const el=$('geoTax'); if(!el) return; const t=GEOT[LANG]||GEOT.en; const groups=(typeof MAPG!=='undefined'?MAPG:[]); const all=GEO.cities.flatMap(c=>c.ids);
  const cnt=g=>all.filter(id=>{ const m=memById[id]; return m&&g.codes.includes(m.code); }).length;
  const codes={}; all.forEach(id=>{ const m=memById[id]; if(m&&m.code) codes[m.code]=(codes[m.code]||0)+1; }); const order=Object.keys(codes).sort((a,b)=>a.localeCompare(b,undefined,{numeric:true}));
  const nm=c=>{ const m=D.members.find(x=>x.code===c); return c+' '+(m?segName(m):''); };
  el.innerHTML=`<span>${esc(t.tax)}</span><button type="button" data-st="" class="${!GFILT.stage&&!GFILT.code?'on':''}">${esc(t.taxAll)}<span class="n">${all.length}</span></button>`+groups.map(g=>{ const n=cnt(g); return n?`<button type="button" data-st="${g.id}" class="${GFILT.stage===g.id&&!GFILT.code?'on':''}">${esc(L(g.t))}<span class="n">${n}</span></button>`:''; }).join('')+
    `<select data-code="1"><option value="">${esc(t.taxCode)}</option>${order.map(c=>`<option value="${esc(c)}"${GFILT.code===c?' selected':''}>${esc(nm(c))} (${codes[c]})</option>`).join('')}</select>`;
  const apply=()=>{ GSEL=null; geoLoupeHide(); geoTax(); geoFoci(); geoApply(); geoSide(); $('geoLegend').innerHTML=geoLegendHtml(); $('geoLegend').querySelectorAll('input[data-lay]').forEach(i=>i.onchange=()=>{ GLAY[i.dataset.lay]=i.checked; geoApply(); }); };
  el.querySelectorAll('button[data-st]').forEach(b=>b.onclick=()=>{ const v=b.dataset.st||null; GFILT.code=null; GFILT.stage=(GFILT.stage===v)?null:v; apply(); });
  el.querySelector('select[data-code]').onchange=e=>{ GFILT.code=e.target.value||null; GFILT.stage=null; apply(); }; }
function geoJump(){ const el=$('geoJump'); if(!el) return; const t=GEOT[LANG]||GEOT.en; const items=[];
  const txt=id=>{ const e=$(id); return e&&e.textContent.trim(); };
  if($('stats')) items.push(['#stats',t.kpi]); if(txt('radarH')) items.push(['#radarH',txt('radarH')]); if(txt('topH')) items.push(['#topH',txt('topH')]);
  const ca=$('cafoot')&&$('cafoot').querySelector('h2'); if(ca) items.push(['#cafoot',ca.textContent.trim()]);
  ['diffH','capH','moneyH','gapH','whatifH','valH'].forEach(id=>{ const e=$(id); if(e&&e.textContent.trim()&&e.closest('div')&&e.closest('div').style.display!=='none') items.push(['#'+id,e.textContent.trim()]); });
  el.innerHTML=`<span>${esc(t.jump)}</span>`+items.map(([h,l])=>`<button type="button" data-j="${esc(h)}">${esc(l)}</button>`).join('');
  el.querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>{ const j=b.dataset.j; if(j.startsWith('tab:')){ showTab(j.slice(4)); window.scrollTo({top:0,behavior:'smooth'}); return; } showTab('overview'); const e=document.querySelector(j); if(!e) return; const go=()=>{ const y=e.getBoundingClientRect().top+window.scrollY-8; const de=document.documentElement, sb=de.style.scrollBehavior; de.style.scrollBehavior='auto'; window.scrollTo({top:y,behavior:'instant'}); de.style.scrollBehavior=sb; }; go(); requestAnimationFrame(()=>requestAnimationFrame(go)); setTimeout(go,300); }); }   // instant jump (a smooth scroll over a long page is cancelled by any touch and stops short); re-aimed after the tab re-render
let GLT=null;
function geoLoupeHide(){ clearTimeout(GLT); GLT=null; const l=$('geoLoupe'); if(l){ l.classList.remove('on'); l.dataset.key=''; } }
function geoLoupeShow(c,ev){   // magnifier for a complex spot: zoom level at which the merged cities separate, rendered in an inset; click = zoom the map there
  const l=$('geoLoupe'), map=$('geoMap'), svg=$('geoSvg'); if(!l) return; const t=GEOT[LANG]||GEOT.en; const bw=svg.getBoundingClientRect().width||GEO.W; const s0=GZ.w/bw;
  const names=new Set(c.m.map(x=>x.name)); let s2=s0; for(let k=0;k<12;k++){ s2/=1.5; const cl=geoClusterAt(s2).filter(o=>o.m.some(x=>names.has(x.name))); if(cl.length>=c.m.length) break; if(s2<GEO.W*0.02/bw) break; }
  const LW=300*s2, LH=220*s2; const Z={x:c.x-LW/2,y:c.y-LH/2,w:LW,h:LH}; const cl=geoClusterAt(s2).filter(o=>o.x>=Z.x-20*s2&&o.x<=Z.x+Z.w+20*s2&&o.y>=Z.y-20*s2&&o.y<=Z.y+Z.h+20*s2);
  const dom=ids=>{ const x=geoSecOf(ids); return x.length?`var(--seg-${x[0][0]})`:'var(--accent)'; };
  const taken={}; const pois=GEO.pois.map((p,i)=>({p,i})).filter(o=>GLAY[layOf(o.p)]!==false&&o.p.x>=Z.x-20*s2&&o.p.x<=Z.x+Z.w+20*s2&&o.p.y>=Z.y-20*s2&&o.p.y<=Z.y+Z.h+20*s2).sort((a,b)=>(PRIO[layOf(a.p)]??5)-(PRIO[layOf(b.p)]??5))
    .map(({p,i})=>{ let ox=0,oy=0; const near=GLAY.cities?cl.map(cc=>({cc,d:Math.hypot(cc.x-p.x,cc.y-p.y)/s2})).sort((a,b)=>a.d-b.d)[0]:null; if(near&&near.d<geoR(near.cc.n)+8){ const r=geoR(near.cc.n); ox=r+8; oy=-Math.min(r*0.6,8); } const key=Math.round(p.x/s2/8)+':'+Math.round(p.y/s2/8); const k=taken[key]=(taken[key]||0)+1; ox+=(k-1)*16; return {p,i,ox,oy}; });
  pois.forEach((m,j)=>{ let g=0; while(g++<12&&pois.slice(0,j).some(o=>Math.hypot(o.p.x/s2+o.ox-(m.p.x/s2+m.ox),o.p.y/s2+o.oy-(m.p.y/s2+m.oy))<15)) m.ox+=16; });
  l.innerHTML=`<div class="lh"><b>${esc(c.m.map(x=>x.name).slice(0,3).join(' · '))}${c.m.length>3?` +${c.m.length-3}`:''} ${c.n}</b><span>${esc(t.loupe)}</span></div><svg viewBox="${Z.x.toFixed(1)} ${Z.y.toFixed(1)} ${Z.w.toFixed(1)} ${Z.h.toFixed(1)}"><g class="land">${GEO.host?`<path class="host" d="${GEO.host.d}"/>`:''}${GEO.neigh.map(n=>`<path class="nb${n.kind==='state'?' st':''}" d="${n.d}"/>`).join('')}<path class="co" d="${GEO.country.d}"/></g><g class="cities">${GLAY.cities?cl.map((o,i)=>{ const r=geoR(o.n); return `<g class="cty" data-i="${i}" data-x="${o.x}" data-y="${o.y}" data-r="${r.toFixed(1)}" data-n="${o.n}" transform="translate(${o.x} ${o.y}) scale(${s2.toFixed(4)})"><circle class="d" r="${r.toFixed(1)}" style="fill:${dom(o.ids)}"/>${o.n>1?`<text class="cnt">${o.n}</text>`:''}<text class="lb" x="${(r+3).toFixed(1)}" y="4">${esc(o.name)}${o.m.length>1?` +${o.m.length-1}`:''}</text></g>`; }).join(''):''}</g><g class="pois">${pois.slice().reverse().map(({p,ox,oy})=>`<g class="poi" data-x="${p.x}" data-y="${p.y}" data-ox="${ox.toFixed(1)}" data-oy="${oy.toFixed(1)}" transform="translate(${p.x} ${p.y}) scale(${s2.toFixed(4)}) translate(${ox.toFixed(1)} ${oy.toFixed(1)})">${geoMarker(p.l,5.5,p.cand)}</g>`).join('')}</g></svg>`;
  l.classList.add('on'); l.dataset.key=c.key; geoLabels(s2,l.querySelector('svg'),Z);
  const r=map.getBoundingClientRect(); let x=ev.clientX-r.left+18, y=ev.clientY-r.top+18; if(x+300>r.width-8) x=Math.max(8,ev.clientX-r.left-318); if(y+250>r.height-8) y=Math.max(8,ev.clientY-r.top-250); l.style.left=x+'px'; l.style.top=y+'px';
  l.onclick=()=>{ const asp=geoAsp(); const w=Math.max(Z.w, Z.h/asp)*1.15; GZ={x:c.x-w/2,y:c.y-w*asp/2,w:w,h:w*asp}; GFOCUS=null; geoLoupeHide(); geoFoci(); geoApply(); };
  l.onpointerleave=()=>geoLoupeHide(); }
function geoBind(){ const svg=$('geoSvg'), tip=$('geoTip'), map=$('geoMap');
  const place=(ev)=>{ const r=map.getBoundingClientRect(); let x=ev.clientX-r.left+14, y=ev.clientY-r.top+12; tip.style.display='block'; const tw=tip.offsetWidth, th=tip.offsetHeight; if(x+tw>r.width-6) x=Math.max(6,ev.clientX-r.left-tw-14); if(y+th>r.height-6) y=Math.max(6,r.height-th-6); tip.style.left=x+'px'; tip.style.top=y+'px'; };
  const hide=()=>{ if(!GPIN){ tip.style.display='none'; tip.classList.remove('pin'); } };
  svg.querySelectorAll('g.cty').forEach(g=>{ const c=GCL[+g.dataset.i]; const complex=c.m.length>1||GEO.pois.filter(p=>GLAY[layOf(p)]!==false&&Math.hypot(p.x-c.x,p.y-c.y)/(GZ.w/(svg.getBoundingClientRect().width||GEO.W))<geoR(c.n)+24).length>=2;
    g.addEventListener('pointerenter',ev=>{ if(GPIN) return; if(complex&&ev.pointerType!=='touch'){ clearTimeout(GLT); const cx=ev.clientX, cy=ev.clientY; GLT=setTimeout(()=>geoLoupeShow(c,{clientX:cx,clientY:cy}),350); tip.style.display='none'; return; } tip.innerHTML=geoTipCity(c); place(ev); });
    g.addEventListener('pointermove',ev=>{ if(!GPIN&&!complex) place(ev); });
    g.addEventListener('pointerleave',ev=>{ hide(); clearTimeout(GLT); GLT=null; const l=$('geoLoupe'); if(l.classList.contains('on')&&ev.relatedTarget&&l.contains(ev.relatedTarget)) return; setTimeout(()=>{ if(!l.matches(':hover')) geoLoupeHide(); },120); }); });
  svg.querySelectorAll('g.poi').forEach(g=>{ const p=GEO.pois[+g.dataset.p]; g.addEventListener('pointerenter',ev=>{ if(GPIN) return; tip.innerHTML=geoTipPoi(p,false); place(ev); }); g.addEventListener('pointermove',ev=>{ if(!GPIN) place(ev); }); g.addEventListener('pointerleave',hide); }); }
function geoTap(target,ev){ if(target&&target.closest('.geo-loupe')) return; geoLoupeHide(); const svg=$('geoSvg'), tip=$('geoTip'), map=$('geoMap'); const gc=target&&target.closest('g.cty'), gp=target&&target.closest('g.poi');
  const place=()=>{ const r=map.getBoundingClientRect(); let x=ev.clientX-r.left+14, y=ev.clientY-r.top+12; tip.style.display='block'; const tw=tip.offsetWidth, th=tip.offsetHeight; if(x+tw>r.width-6) x=Math.max(6,ev.clientX-r.left-tw-14); if(y+th>r.height-6) y=Math.max(6,r.height-th-6); tip.style.left=x+'px'; tip.style.top=y+'px'; };
  if(gc){ const c=GCL[+gc.dataset.i]; GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); GSEL=(GSEL===c.key)?null:c.key; svg.querySelectorAll('g.cty').forEach(x=>x.classList.toggle('sel',GCL[+x.dataset.i].key===GSEL)); geoSide(); return; }
  if(gp){ const p=GEO.pois[+gp.dataset.p]; if(GPIN===p){ GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); return; } GPIN=p; tip.innerHTML=geoTipPoi(p,true); tip.classList.add('pin'); place(); tip.querySelectorAll('[data-act="go"]').forEach(a=>a.onclick=ev2=>{ ev2.preventDefault(); goMember(a.dataset.go); }); return; }
  if(GPIN){ GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); } if(target&&target.closest('svg')){ $('geoLegend').classList.remove('on'); $('geoLegBtn').classList.remove('on'); } }
function renderGeo(){ const el=$('geo'); if(!el) return; if(!GEO||!GEO.cities){ el.style.display='none'; return; } if(GLAY._auto===undefined){ GLAY._auto=true; GLAY.routes=(GEO.routes||[]).filter(r=>!r.cand).length<=12; } /* dense route sets (US, CN) start switched off; the legend toggles them */ if(!GEO._base){ GEO._base=GEO.pois.slice(); GEO._caps=geoCapPois(); } const t=GEOT[LANG]||GEOT.en; $('geoH').textContent=t.h; $('geoLegend').innerHTML=geoLegendHtml(); $('geoLegBtn').title=t.legend; $('geoLegend').querySelectorAll('input[data-lay]').forEach(i=>i.onchange=()=>{ GLAY[i.dataset.lay]=i.checked; geoApply(); }); $('geoLegend').querySelectorAll('[data-far]').forEach(b=>b.onclick=()=>{ GSEL=b.dataset.far; $('geoLegend').classList.remove('on'); $('geoLegBtn').classList.remove('on'); geoSide(); });
  const svg=$('geoSvg'), map=$('geoMap'), tip=$('geoTip'); svg.style.setProperty('--asp',(GEO.W/GEO.H).toFixed(3)); if(!GZ){ const asp=geoAsp(); const w=Math.max(GEO.W, GEO.H/asp); GZ={x:(GEO.W-w)/2,y:(GEO.H-w*asp)/2,w:w,h:w*asp}; }
  svg.innerHTML=`<g class="land">${GEO.host?`<path class="host" d="${GEO.host.d}"/>`:''}${GEO.neigh.map(n=>`<path class="nb${n.kind==='state'?' st':''}" d="${n.d}"><title>${esc(n.n)}</title></path>`).join('')}<path class="co" d="${GEO.country.d}"/></g><g class="routes"></g><g class="cities"></g><g class="pois"></g>`;
  geoApply(); geoFoci(); geoSide(); geoJump(); geoTax();
  map.querySelectorAll('.geo-ctl button').forEach(b=>b.onclick=()=>{ const z=b.dataset.z; if(z==='leg'){ const on=$('geoLegend').classList.toggle('on'); b.classList.toggle('on',on); return; } if(z==='reset') geoReset(); else geoZoomBy(z==='in'?1.6:1/1.6); });
  if(!map.dataset.bound){ map.dataset.bound='1'; const ptr=new Map(); let drag=null, pinch=null;
    const toMap=(cx,cy)=>{ const r=svg.getBoundingClientRect(); return [GZ.x+(cx-r.left)/r.width*GZ.w, GZ.y+(cy-r.top)/r.height*GZ.h]; };
    // zoom and pan are bound to the SVG only – the rows under the map (foci, taxonomy) and the page keep normal scrolling
    svg.addEventListener('wheel',ev=>{ geoLoupeHide(); ev.preventDefault(); const [mx,my]=toMap(ev.clientX,ev.clientY); geoZoomBy(ev.deltaY<0?1.25:1/1.25,mx,my); },{passive:false});
    svg.addEventListener('pointerdown',ev=>{ ptr.set(ev.pointerId,[ev.clientX,ev.clientY]); svg.setPointerCapture(ev.pointerId); if(ptr.size===1){ drag={x:ev.clientX,y:ev.clientY,z:{...GZ},moved:false,t:ev.target}; } else if(ptr.size===2){ const a=[...ptr.values()]; pinch={d:Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]),z:{...GZ},c:[(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2]}; drag=null; } });
    svg.addEventListener('pointermove',ev=>{ if(!ptr.has(ev.pointerId)) return; ptr.set(ev.pointerId,[ev.clientX,ev.clientY]); const r=svg.getBoundingClientRect();
      if(pinch&&ptr.size===2){ const a=[...ptr.values()]; const d=Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]); const k=Math.min(4,Math.max(0.25,pinch.d/Math.max(1,d))); const [mx,my]=[pinch.z.x+(pinch.c[0]-r.left)/r.width*pinch.z.w, pinch.z.y+(pinch.c[1]-r.top)/r.height*pinch.z.h]; const nw=Math.min(GEO.W*1.4,Math.max(GEO.W*0.03,pinch.z.w*k)); const kk=nw/pinch.z.w; GZ={x:mx-(mx-pinch.z.x)*kk,y:my-(my-pinch.z.y)*kk,w:nw,h:pinch.z.h*kk}; geoApply(); return; }
      if(drag){ const dx=(ev.clientX-drag.x)/r.width*drag.z.w, dy=(ev.clientY-drag.y)/r.height*drag.z.h; if(Math.abs(ev.clientX-drag.x)+Math.abs(ev.clientY-drag.y)>3){ drag.moved=true; svg.classList.add('drag'); } GZ={x:drag.z.x-dx,y:drag.z.y-dy,w:drag.z.w,h:drag.z.h}; svg.setAttribute('viewBox',`${GZ.x.toFixed(1)} ${GZ.y.toFixed(1)} ${GZ.w.toFixed(1)} ${GZ.h.toFixed(1)}`); } });
    const up=ev=>{ ptr.delete(ev.pointerId); if(ptr.size<2) pinch=null; if(ptr.size===0){ if(drag&&drag.moved){ GFOCUS=null; geoFoci(); geoApply(); } else if(drag) geoTap(drag.t,ev); drag=null; svg.classList.remove('drag'); } };
    svg.addEventListener('pointerup',up); svg.addEventListener('pointercancel',up); svg.addEventListener('pointerleave',ev=>{ if(ptr.size===0&&!GPIN){ tip.style.display='none'; tip.classList.remove('pin'); } });
    let rt=null; window.addEventListener('resize',()=>{ clearTimeout(rt); rt=setTimeout(()=>{ if(GFOCUS===null) geoReset(); else geoApply(); },150); }); }
}
"""
