# Geographic map block for country radar pages: inserted at the top of the Overview (first thing a visitor
# coming from the hub map sees). Data: <CC>/geo.json from tools/gen_geo.mjs (country outline, organisations per
# city = GeoNames city centres, hub layers present in the country, Silicon Atlas candidate nodes).
# Used by build_country_page.py: from geo_block import GEO_CSS, GEO_HTML, GEO_JS
GEO_CSS = """
:root{--accent:var(--blue)}
.geo{margin:0 0 18px}
.geo h2{margin:0 0 4px}
.geo-wrap{display:grid;grid-template-columns:minmax(0,2.2fr) minmax(220px,1fr);gap:12px;align-items:start}
@media (max-width:860px){.geo-wrap{grid-template-columns:1fr}}
.geo-map{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none}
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
.geo-map .poi.cand .sh{stroke-dasharray:2 1.5;opacity:.85}
.geo-map .poi text{font:600 10.5px Inter,system-ui,sans-serif;fill:#E03131;paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round;pointer-events:none}
.geo-ctl{position:absolute;right:8px;top:8px;display:flex;flex-direction:column;gap:4px}
.geo-ctl button,.geo-foci button{font:600 13px/1 inherit;width:30px;height:30px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;box-shadow:var(--shadow)}
.geo-foci{display:flex;flex-wrap:wrap;gap:4px;padding:6px 8px;border-top:1px solid var(--line)}
.geo-foci:empty{display:none}
.geo-foci button{width:auto;height:auto;padding:5px 9px;font-size:11.5px;font-weight:600;border-radius:999px}
.geo-foci button.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.geo-map .tip{max-width:300px}
.geo-map .tip .links{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:6px}
.geo-map .tip .links a{color:var(--accent);text-decoration:none;font-weight:600}
.geo-map .tip.pin{pointer-events:auto}
.geo-map .tip .act{color:var(--muted);font-size:11px;margin-top:4px}
.geo-side{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px;min-width:0;font-size:12.5px}
.geo-side h3{margin:0 0 6px;font-size:14px}
.geo-side .geo-leg{display:flex;flex-direction:column;gap:5px;margin:0 0 10px;color:var(--muted);font-size:12px}
.geo-side .geo-leg span{display:flex;align-items:center;gap:7px}
.geo-side .geo-leg svg{width:16px;height:16px;flex:0 0 16px}
.geo-side .vc-chips{display:flex;flex-wrap:wrap;gap:4px;max-height:280px;overflow:auto}
.geo-side .geo-kv{color:var(--muted);line-height:1.4}
.geo-side .geo-kv b{color:var(--ink)}
.geo-side .links{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:6px}
.geo-side .links a{color:var(--accent);text-decoration:none;font-weight:600}
.geo-note{font-size:11.5px;color:var(--muted);margin:6px 0 0;line-height:1.4}
.geo-side .chip.cand{color:var(--warn);border:1px solid var(--warn);background:transparent}
.geo-far{margin-top:10px;font-size:12px;color:var(--muted)}.geo-far summary{cursor:pointer;font-weight:600;color:var(--accent)}
"""
GEO_HTML = """    <div class="geo" id="geo">
      <h2 id="geoH"></h2>
      <p class="sub" id="geoSub"></p>
      <div class="geo-wrap">
        <div class="geo-map" id="geoMap">
          <svg id="geoSvg" xmlns="http://www.w3.org/2000/svg"></svg>
          <div class="geo-ctl"><button type="button" data-z="in" aria-label="zoom in">+</button><button type="button" data-z="out" aria-label="zoom out">−</button><button type="button" data-z="reset" aria-label="reset">⟲</button></div>
          <div class="geo-foci" id="geoFoci"></div>
          <div class="tip" id="geoTip"></div>
        </div>
        <div class="geo-side" id="geoSide"></div>
      </div>
      <p class="geo-note" id="geoNote"></p>
    </div>
"""
GEO_JS = r"""
const GEOT={cs:{h:'Mapa organizací a kritických uzlů',sub:'Tečky jsou města s organizacemi radaru (velikost = počet, barva = převažující sektor); kliknutím na tečku se vpravo zobrazí seznam firem, kliknutím na firmu její karta. Značky jsou vrstvy z globální mapy: kritické uzly Silicon Atlas (čárkovaně = kandidát uzlu k validaci) a stopa Chips Act, pokud v zemi je. Kolečkem myši, tahem nebo tlačítky mapu přiblížíte; tlačítka vlevo dole přiblíží jednotlivé klastry.',org:'organizace',orgs:'organizací',city:'město s organizacemi radaru (velikost = počet)',cn:'kritický uzel Silicon Atlas',cand:'kandidát uzlu Silicon Atlas (k validaci)',ccc:'kompetenční centrum Chips Act',pl:'pilotní linka Chips Act',det:'EuroCDP design enablement team',foak:'FOAK fabrika (status IPF/OEF)',sea:'klastr Silicon Europe',ipcei:'město s účastníky IPCEI',corp:'provoz mimoevropské korporace',su:'start-up',side:'Klikněte na město',sideSub:'Vpravo se zobrazí firmy a instituce ve zvoleném městě; najetím myší na značku se zobrazí popis.',sector:'sektory',hover:'klik: seznam organizací',more:'dalších',maps:'Google Maps',earth:'Google Earth',hub:'Globální mapa',atlas:'Silicon Atlas',share:'globální podíl',choke:'úzké hrdlo',cnd:'kandidát',all:'celá země',allMap:'vše na mapě',region:'region',far:'Mimo mapu',farSub:'organizací v místech mimo zobrazenou oblast',note:'Poloha organizací = střed města podle GeoNames (ne adresa provozu); přesné body jen u kritických uzlů. Obrysy: Natural Earth. Kandidáti uzlů jsou odvozeni z datasetu radaru a čekají na validaci vlastníkem Silicon Atlas.',unpin:'klik mimo: zavřít',pin:'klik: připnout'},
 en:{h:'Map of organisations and critical nodes',sub:'Dots are cities with radar organisations (size = count, colour = dominant sector); click a dot to list the companies on the right, click a company to open its card. Markers are the layers of the global map: Silicon Atlas critical nodes (dashed = node candidate awaiting validation) and the Chips Act footprint where the country has one. Zoom with the mouse wheel, by dragging or with the buttons; the buttons at the bottom left zoom to the individual clusters.',org:'organisation',orgs:'organisations',city:'city with radar organisations (size = count)',cn:'Silicon Atlas critical node',cand:'Silicon Atlas node candidate (awaiting validation)',ccc:'Chips Act competence centre',pl:'Chips Act pilot line',det:'EuroCDP design enablement team',foak:'first-of-a-kind fab (IPF/OEF status)',sea:'Silicon Europe cluster',ipcei:'city with IPCEI participants',corp:'non-EU corporation site',su:'start-up',side:'Click a city',sideSub:'The companies and institutes of the selected city appear here; hover a marker for its description.',sector:'sectors',hover:'click: list of organisations',more:'more',maps:'Google Maps',earth:'Google Earth',hub:'Global map',atlas:'Silicon Atlas',share:'global share',choke:'chokepoint',cnd:'candidate',all:'whole country',allMap:'all on the map',region:'region',far:'Outside the map',farSub:'organisations in places beyond the mapped area',note:'Organisation positions = city centre from GeoNames (not the site address); precise points only for critical nodes. Outlines: Natural Earth. Node candidates are derived from the radar dataset and await validation by the Silicon Atlas owner.',unpin:'click elsewhere: close',pin:'click: pin'},
 de:{h:'Karte der Organisationen und kritischen Knoten',sub:'Punkte sind Städte mit Radar-Organisationen (Größe = Anzahl, Farbe = dominierender Sektor); Klick auf einen Punkt listet die Unternehmen rechts auf, Klick auf ein Unternehmen öffnet seine Karte. Marker sind die Ebenen der globalen Karte: kritische Knoten des Silicon Atlas (gestrichelt = Knotenkandidat zur Validierung) und der Chips-Act-Fußabdruck, sofern vorhanden. Zoomen mit dem Mausrad, durch Ziehen oder mit den Schaltflächen; die Schaltflächen unten links zoomen auf die einzelnen Cluster.',org:'Organisation',orgs:'Organisationen',city:'Stadt mit Radar-Organisationen (Größe = Anzahl)',cn:'kritischer Knoten Silicon Atlas',cand:'Knotenkandidat Silicon Atlas (zur Validierung)',ccc:'Chips-Act-Kompetenzzentrum',pl:'Chips-Act-Pilotlinie',det:'EuroCDP Design Enablement Team',foak:'FOAK-Fab (IPF/OEF-Status)',sea:'Silicon-Europe-Cluster',ipcei:'Stadt mit IPCEI-Teilnehmern',corp:'Standort eines Nicht-EU-Konzerns',su:'Start-up',side:'Stadt anklicken',sideSub:'Hier erscheinen die Unternehmen und Institute der gewählten Stadt; Mauszeiger auf einen Marker zeigt die Beschreibung.',sector:'Sektoren',hover:'Klick: Liste der Organisationen',more:'weitere',maps:'Google Maps',earth:'Google Earth',hub:'Globale Karte',atlas:'Silicon Atlas',share:'Weltanteil',choke:'Engpass',cnd:'Kandidat',all:'ganzes Land',allMap:'alles auf der Karte',region:'Region',far:'Außerhalb der Karte',farSub:'Organisationen an Orten außerhalb des Kartenausschnitts',note:'Position der Organisationen = Stadtzentrum nach GeoNames (nicht die Standortadresse); genaue Punkte nur bei kritischen Knoten. Umrisse: Natural Earth. Knotenkandidaten sind aus dem Radar-Datensatz abgeleitet und warten auf die Validierung durch den Eigentümer des Silicon Atlas.',unpin:'Klick daneben: schließen',pin:'Klick: anheften'}};
const GLCOL={ccc:'#0B7285',pl:'#6741D9',det:'#2B8A3E',foak:'#1F2A44',sea:'#E67700',corp:'#C2255C',su:'#F08C00',cn:'#E03131',ipcei:'#1971C2'};
function geoMarker(l,r,cand){ const c=GLCOL[l]||'#555', x=0,y=0;
  if(l==='ccc') return `<rect class="sh" x="${-r}" y="${-r}" width="${2*r}" height="${2*r}" rx="1.5" fill="${c}"/>`;
  if(l==='pl') return `<path class="sh" d="M0,${-r*1.15} L${r*1.1},${r*0.8} L${-r*1.1},${r*0.8} Z" fill="${c}"/>`;
  if(l==='det') return `<path class="sh" d="M0,${-r*1.2} L${r*1.2},0 L0,${r*1.2} L${-r*1.2},0 Z" fill="${c}"/>`;
  if(l==='foak') return `<circle class="sh" r="${r*1.15}" fill="${c}"/><text y="${r*0.08}" text-anchor="middle" dominant-baseline="central" font-size="${(r*1.75).toFixed(1)}" font-weight="800" font-family="Inter,Arial,sans-serif" fill="#fff" style="pointer-events:none">1</text>`;
  if(l==='cn') return `<circle class="sh" r="${r*1.3}" fill="${c}"${cand?' fill-opacity=".8"':''}/><circle r="${r*0.75}" fill="none" stroke="#fff" stroke-width="${(r*0.28).toFixed(2)}" style="pointer-events:none"/><circle r="${r*0.28}" fill="#fff" style="pointer-events:none"/>`;
  if(l==='ipcei'){ const R=r*1.35,q=r*0.62; return `<path class="sh" d="M0,${-R} L${R},0 L0,${R} L${-R},0 Z" fill="${c}"/><path d="M0,${-q} L${q},0 L0,${q} L${-q},0 Z" fill="none" stroke="#fff" stroke-width="${(r*0.26).toFixed(2)}" style="pointer-events:none"/>`; }
  if(l==='corp'){ const h=r*1.15,w=r; return `<path class="sh" d="M${-w/2},${-h} L${w/2},${-h} L${w},0 L${w/2},${h} L${-w/2},${h} L${-w},0 Z" fill="${c}"/>`; }
  if(l==='su'){ const R=r*1.3,q=r*0.55; let d=''; for(let i=0;i<10;i++){ const a=-Math.PI/2+i*Math.PI/5, rr=i%2?q:R; d+=(i?'L':'M')+(rr*Math.cos(a)).toFixed(1)+','+(rr*Math.sin(a)).toFixed(1);} return `<path class="sh" d="${d}Z" fill="${c}"/>`; }
  return `<circle class="sh" r="${r*0.95}" fill="${c}"/>`; }
const GEO=D.geo||null; let GZ=null, GSEL=null, GPIN=null, GFOCUS=null, GCL=[];
const gmapsQ=q=>'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(q);
const gearthQ=q=>'https://earth.google.com/web/search/'+encodeURIComponent(q)+'/';
const gearthLL=(lat,lon,alt,q)=>`https://earth.google.com/web/@${lat},${lon},${alt}a,${alt*3}d,35y,0h,0t,0r`;
const geoR=n=>4+2.6*Math.sqrt(n);
function geoClusterAt(s){   // cities whose dots overlap at the current zoom merge into the larger one; they separate when zooming in
  const out=[]; GEO.cities.forEach(c=>{ const x=c.x/s,y=c.y/s; const g=out.find(o=>Math.hypot(o.sx-x,o.sy-y)<(geoR(o.n)+geoR(c.n))*0.85); if(g){ g.n+=c.n; g.ids.push(...c.ids); g.m.push(c); } else out.push({key:c.name,name:c.name,x:c.x,y:c.y,sx:x,sy:y,lat:c.lat,lon:c.lon,n:c.n,ids:[...c.ids],m:[c]}); });
  out.forEach(o=>{ o.key=o.m.map(c=>c.name).join('|'); }); return out; }
function geoClusters(){ return geoClusterAt(GEO.W/420).filter(g=>g.n>=2||GEO.cities.length<=3).sort((a,b)=>b.n-a.n).slice(0,6); }   // clusters as seen on a ~420 px wide map
function geoBoxFor(pts){ let x0=Infinity,y0=Infinity,x1=-Infinity,y1=-Infinity; pts.forEach(p=>{x0=Math.min(x0,p.x);y0=Math.min(y0,p.y);x1=Math.max(x1,p.x);y1=Math.max(y1,p.y)});
  const asp=1/geoAsp(); let w=Math.max((x1-x0)*1.6, 60*asp), h=Math.max((y1-y0)*1.6, 60); if(w/h<asp) w=h*asp; else h=w/asp; w=Math.max(w,GEO.W*0.12); h=w/asp; return {x:(x0+x1)/2-w/2,y:(y0+y1)/2-h/2,w,h}; }
function geoSecOf(ids){ const cnt={}; ids.forEach(id=>{ const m=memById[id]; if(m) cnt[m.s]=(cnt[m.s]||0)+1; }); return Object.entries(cnt).sort((a,b)=>b[1]-a[1]); }
function geoSegLabel(sid){ const sg=(D.segments||[]).find(x=>x.id===sid); return sg?String(L({cs:sg.cs,en:sg.en,de:sg.de})):sid; }
function geoAsp(){ const b=$('geoSvg').getBoundingClientRect(); return b.width>0&&b.height>0?b.height/b.width:GEO.H/GEO.W; }
function geoApply(){ const svg=$('geoSvg'); if(!svg||!GZ) return; const asp=geoAsp(); const cy=GZ.y+GZ.h/2; GZ.h=GZ.w*asp; GZ.y=cy-GZ.h/2; svg.setAttribute('viewBox',`${GZ.x.toFixed(1)} ${GZ.y.toFixed(1)} ${GZ.w.toFixed(1)} ${GZ.h.toFixed(1)}`); const bw=svg.getBoundingClientRect().width||GEO.W; const s=GZ.w/bw; geoDraw(s); geoLabels(s); }   // s = map units per CSS pixel: markers and labels keep their screen size
function geoDraw(s){ const svg=$('geoSvg'); const t=GEOT[LANG]||GEOT.en; GCL=geoClusterAt(s); if(GSEL&&!GCL.some(c=>c.key===GSEL)) { const sel=GCL.find(c=>c.key.split('|').includes(GSEL.split('|')[0])); GSEL=sel?sel.key:null; }
  const dom=ids=>{ const x=geoSecOf(ids); return x.length?`var(--seg-${x[0][0]})`:'var(--accent)'; };
  const gc=svg.querySelector('g.cities'); gc.innerHTML=GCL.map((c,i)=>{ const r=geoR(c.n); return `<g class="cty${GSEL===c.key?' sel':''}" data-i="${i}" data-x="${c.x}" data-y="${c.y}" data-r="${r.toFixed(1)}" data-n="${c.n}" transform="translate(${c.x} ${c.y}) scale(${s.toFixed(4)})"><circle class="d" r="${r.toFixed(1)}" style="fill:${dom(c.ids)}"/>${c.n>1?`<text class="cnt">${c.n}</text>`:''}<text class="lb" x="${(r+3).toFixed(1)}" y="4">${esc(c.name)}${c.m.length>1?` +${c.m.length-1}`:''}</text></g>`; }).join('');
  const taken={}; const gp=svg.querySelector('g.pois'); gp.innerHTML=GEO.pois.map((p,i)=>{ let ox=0,oy=0; const near=GCL.map(c=>({c,d:Math.hypot(c.x-p.x,c.y-p.y)/s})).sort((a,b)=>a.d-b.d)[0]; if(near&&near.d<geoR(near.c.n)+8){ const r=geoR(near.c.n); ox=r+8; oy=-Math.min(r*0.6,8); } const key=Math.round(p.x/s/8)+':'+Math.round(p.y/s/8); const k=taken[key]=(taken[key]||0)+1; ox+=(k-1)*14;
    return `<g class="poi${p.cand?' cand':''}" data-p="${i}" data-x="${p.x}" data-y="${p.y}" data-ox="${ox.toFixed(1)}" data-oy="${oy.toFixed(1)}" transform="translate(${p.x} ${p.y}) scale(${s.toFixed(4)}) translate(${ox.toFixed(1)} ${oy.toFixed(1)})">${geoMarker(p.l,5.5,p.cand)}</g>`; }).join('');
  geoBind(); }
function geoLabels(s){ const svg=$('geoSvg'); const boxes=[]; const cv=document.createElement('canvas').getContext('2d'); cv.font='600 11px Inter,system-ui,sans-serif';
  const items=[...svg.querySelectorAll('g.cty')].map(g=>({g,x:+g.dataset.x/s,y:+g.dataset.y/s,r:+g.dataset.r,n:+g.dataset.n})).sort((a,b)=>b.n-a.n);
  items.forEach(it=>boxes.push({x0:it.x-it.r,y0:it.y-it.r,x1:it.x+it.r,y1:it.y+it.r}));
  svg.querySelectorAll('g.poi').forEach(g=>{ const x=+g.dataset.x/s+(+g.dataset.ox||0),y=+g.dataset.y/s+(+g.dataset.oy||0); boxes.push({x0:x-9,y0:y-9,x1:x+9,y1:y+9}); });
  const vis={x0:GZ.x/s,y0:GZ.y/s,x1:(GZ.x+GZ.w)/s,y1:(GZ.y+GZ.h)/s};
  items.forEach(it=>{ const t=it.g.querySelector('text.lb'); if(!t) return; const w=cv.measureText(t.textContent).width+4, h=13; const r=it.r+3;
    const cand=[[r,4,'start'],[-r,4,'end'],[0,-r-3,'middle'],[0,r+11,'middle']]; let ok=null;
    for(const [dx,dy,an] of cand){ const bx=an==='start'?it.x+dx:an==='end'?it.x+dx-w:it.x-w/2, by=it.y+dy-h+3; const b={x0:bx,y0:by,x1:bx+w,y1:by+h};
      if(b.x0<vis.x0||b.x1>vis.x1||b.y0<vis.y0||b.y1>vis.y1) continue;
      if(!boxes.some(o=>!(b.x1<o.x0||b.x0>o.x1||b.y1<o.y0||b.y0>o.y1))){ ok=[dx,dy,an,b]; break; } }
    if(ok){ t.setAttribute('x',ok[0]); t.setAttribute('y',ok[1]); t.setAttribute('text-anchor',ok[2]); t.style.display=''; boxes.push(ok[3]); } else t.style.display='none'; }); }
function geoZoomBy(f,cx,cy){ const nw=Math.min(GEO.W*1.4,Math.max(GEO.W*0.03,GZ.w/f)); const k=nw/GZ.w; cx=cx==null?GZ.x+GZ.w/2:cx; cy=cy==null?GZ.y+GZ.h/2:cy; GZ={x:cx-(cx-GZ.x)*k,y:cy-(cy-GZ.y)*k,w:nw,h:GZ.h*k}; GFOCUS=null; geoFoci(); geoApply(); }
function geoReset(){ const asp=geoAsp(); const w=Math.max(GEO.W, GEO.H/asp); GZ={x:(GEO.W-w)/2,y:(GEO.H-w*asp)/2,w:w,h:w*asp}; GFOCUS=null; geoFoci(); geoApply(); }
function geoFoci(){ const el=$('geoFoci'); if(!el) return; const t=GEOT[LANG]||GEOT.en; const cl=geoClusters(); if(cl.length<2){ el.innerHTML=''; return; }
  const regName=GEO.isState?(GEO.country.n||t.region):t.all;
  el.innerHTML=`<button type="button" data-f="all" class="${GFOCUS===null?'on':''}">${esc(regName)}</button>`+(GEO.isState?`<button type="button" data-f="map" class="${GFOCUS==='map'?'on':''}">${esc(t.allMap)} <span style="opacity:.7">${GEO.cities.reduce((a,c)=>a+c.n,0)}</span></button>`:'')+cl.map((c,i)=>`<button type="button" data-f="${i}" class="${GFOCUS===i?'on':''}">${esc(c.m.length>1?c.name+' +'+(c.m.length-1):c.name)} <span style="opacity:.7">${c.n}</span></button>`).join('');
  el.querySelectorAll('button').forEach(b=>b.onclick=()=>{ if(b.dataset.f==='all'){ geoReset(); return; } if(b.dataset.f==='map'){ GZ=geoBoxFor(GEO.cities); GZ.w*=0.8; GZ.h*=0.8; GZ.x+=GZ.w*0.125; GZ.y+=GZ.h*0.125; GFOCUS='map'; geoFoci(); geoApply(); return; } const c=cl[+b.dataset.f]; GZ=geoBoxFor(c.m); GFOCUS=+b.dataset.f; geoFoci(); geoApply(); }); }
function geoTipCity(c){ const t=GEOT[LANG]||GEOT.en; const names=c.ids.map(id=>memById[id]).filter(Boolean).sort((a,b)=>ringOf(a.id)-ringOf(b.id)||a.short.localeCompare(b.short)); const sec=geoSecOf(c.ids).slice(0,3).map(([s,n])=>`<span style="color:var(--seg-${esc(s)})">●</span> ${esc(geoSegLabel(s))} ${n}`).join(' · ');
  return `<b>${esc(c.m.map(x=>x.name).join(' · '))}</b><span class="m">${c.n} ${esc(c.n===1?t.org:t.orgs)}</span><div>${names.slice(0,6).map(m=>esc(m.short)).join(', ')}${names.length>6?` +${names.length-6} ${esc(t.more)}`:''}</div><div class="m" style="margin-top:4px">${sec}</div><div class="act">${esc(t.hover)}</div>`; }
function geoTipPoi(p,pinned){ const t=GEOT[LANG]||GEOT.en; const n=LANG==='cs'&&p.nc?p.nc:p.n, host=LANG==='cs'&&p.hostc?p.hostc:p.host, choke=LANG==='cs'&&p.chokec?p.chokec:p.choke;
  const links=[]; if(p.u&&!/claude\.ai/.test(p.u)) links.push(`<a href="${esc(p.u)}" target="_blank" rel="noopener">${esc(p.l==='cn'?t.atlas:'Web')} ↗</a>`);
  links.push(`<a href="${p.l==='cn'?gmapsQ(p.lat+','+p.lon):gmapsQ(p.n+', '+p.city)}" target="_blank" rel="noopener">${esc(t.maps)} ↗</a>`,`<a href="${p.l==='cn'?gearthLL(p.lat,p.lon,4000,p.city):gearthQ(p.n+', '+p.city)}" target="_blank" rel="noopener">${esc(t.earth)} ↗</a>`);
  if(D.meta.hub) links.push(`<a href="${esc(D.meta.hub)}${p.l==='cn'?'#tab=nodes':''}" target="_blank" rel="noopener">${esc(t.hub)} ↗</a>`);
  return `<b>${esc(n)}${p.cand?` <span class="chip cand" style="font-size:10px;padding:1px 5px;margin-left:4px">${esc(t.cnd)}</span>`:''}</b><span class="m">${esc(t[p.l]||p.l)} · ${esc(p.city||'')}</span>${host?`<div>${esc(host)}</div>`:''}${choke?`<div class="m">${esc(t.choke)}: ${esc(choke)}</div>`:''}${p.share!=null?`<div class="m">${esc(t.share)}: ${esc(String(p.share))} %</div>`:''}<div class="links">${links.join('')}</div><div class="act">${esc(pinned?t.unpin:t.pin)}</div>`; }
function geoSide(){ const el=$('geoSide'); if(!el) return; const t=GEOT[LANG]||GEOT.en; const present=new Set(GEO.pois.map(p=>p.cand?'cand':p.l));
  const leg=[`<span><svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="6" style="fill:var(--accent)" stroke="#fff" stroke-width="1.5"/></svg>${esc(t.city)}</span>`]
   .concat(['cn','cand','ccc','pl','det','foak','sea','ipcei','corp','su'].filter(l=>present.has(l)).map(l=>`<span><svg viewBox="0 0 16 16"><g transform="translate(8 8)"${l==='cand'?' class="poi cand"':''}>${geoMarker(l==='cand'?'cn':l,4.5,l==='cand')}</g></svg>${esc(t[l])}</span>`));
  let body=''; const farSel=GSEL&&GSEL.startsWith('far:')?(GEO.far||[]).find(f=>'far:'+f.cc+'|'+f.name===GSEL):null; const c=farSel?{...farSel,m:[farSel],key:GSEL,lat:null}:(GSEL?GCL.find(x=>x.key===GSEL):null);
  if(c){ const ms=c.ids.map(id=>memById[id]).filter(Boolean).sort((a,b)=>ringOf(a.id)-ringOf(b.id)||a.short.localeCompare(b.short));
    body=`<h3>${esc(c.m.map(x=>x.name).join(' · '))} <span style="color:var(--muted);font-weight:500">${c.n}</span></h3><div class="vc-chips">${ms.map(m=>`<button class="vc-chip r${ringOf(m.id)}" data-go="${esc(m.id)}" title="${esc(m.n)} · ${esc(m.city)}" style="--c:var(--seg-${esc(m.s)})"><span class="d"></span>${esc(m.short)}</button>`).join('')}</div><div class="links"><a href="${gmapsQ(c.name+(c.cc?', '+c.cc:''))}" target="_blank" rel="noopener">${esc(t.maps)} ↗</a>${c.lat!=null?`<a href="${gearthLL(c.lat,c.lon,12000,c.name)}" target="_blank" rel="noopener">${esc(t.earth)} ↗</a>`:''}</div>`; }
  else body=`<h3>${esc(t.side)}</h3><div class="geo-kv">${esc(t.sideSub)}</div>`;
  const far=(GEO.far||[]); const farH=far.length?`<details class="geo-far"><summary>${esc(t.far)}: ${far.reduce((a,f)=>a+f.n,0)} ${esc(t.farSub)}</summary><div class="vc-chips" style="margin-top:6px">${far.slice().sort((a,b)=>b.n-a.n||a.name.localeCompare(b.name)).map(f=>`<button type="button" class="vc-stbtn" style="padding:4px 8px;font-size:11.5px" data-far="far:${esc(f.cc+'|'+f.name)}">${esc(f.name)} <span class="n">${f.cc} · ${f.n}</span></button>`).join('')}</div></details>`:'';
  el.innerHTML=`<div class="geo-leg">${leg.join('')}</div>${body}${farH}`;
  el.querySelectorAll('[data-far]').forEach(b=>b.onclick=()=>{ GSEL=(GSEL===b.dataset.far)?null:b.dataset.far; $('geoSvg').querySelectorAll('g.cty').forEach(x=>x.classList.remove('sel')); geoSide(); });
  el.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>goMember(b.dataset.go)); }
function geoBind(){ const svg=$('geoSvg'), tip=$('geoTip'), map=$('geoMap');
  const place=(ev)=>{ const r=map.getBoundingClientRect(); let x=ev.clientX-r.left+14, y=ev.clientY-r.top+12; tip.style.display='block'; const tw=tip.offsetWidth, th=tip.offsetHeight; if(x+tw>r.width-6) x=Math.max(6,ev.clientX-r.left-tw-14); if(y+th>r.height-6) y=Math.max(6,r.height-th-6); tip.style.left=x+'px'; tip.style.top=y+'px'; };
  const hide=()=>{ if(!GPIN){ tip.style.display='none'; tip.classList.remove('pin'); } };
  svg.querySelectorAll('g.cty').forEach(g=>{ const c=GCL[+g.dataset.i]; g.addEventListener('pointerenter',ev=>{ if(GPIN) return; tip.innerHTML=geoTipCity(c); place(ev); }); g.addEventListener('pointermove',ev=>{ if(!GPIN) place(ev); }); g.addEventListener('pointerleave',hide); });
  svg.querySelectorAll('g.poi').forEach(g=>{ const p=GEO.pois[+g.dataset.p]; g.addEventListener('pointerenter',ev=>{ if(GPIN) return; tip.innerHTML=geoTipPoi(p,false); place(ev); }); g.addEventListener('pointermove',ev=>{ if(!GPIN) place(ev); }); g.addEventListener('pointerleave',hide); }); }
function geoTap(target,ev){ const svg=$('geoSvg'), tip=$('geoTip'), map=$('geoMap'); const gc=target&&target.closest('g.cty'), gp=target&&target.closest('g.poi');
  const place=()=>{ const r=map.getBoundingClientRect(); let x=ev.clientX-r.left+14, y=ev.clientY-r.top+12; tip.style.display='block'; const tw=tip.offsetWidth, th=tip.offsetHeight; if(x+tw>r.width-6) x=Math.max(6,ev.clientX-r.left-tw-14); if(y+th>r.height-6) y=Math.max(6,r.height-th-6); tip.style.left=x+'px'; tip.style.top=y+'px'; };
  if(gc){ const c=GCL[+gc.dataset.i]; GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); GSEL=(GSEL===c.key)?null:c.key; svg.querySelectorAll('g.cty').forEach(x=>x.classList.toggle('sel',GCL[+x.dataset.i].key===GSEL)); geoSide(); return; }
  if(gp){ const p=GEO.pois[+gp.dataset.p]; if(GPIN===p){ GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); return; } GPIN=p; tip.innerHTML=geoTipPoi(p,true); tip.classList.add('pin'); place(); return; }
  if(GPIN){ GPIN=null; tip.style.display='none'; tip.classList.remove('pin'); } }
function renderGeo(){ const el=$('geo'); if(!el) return; if(!GEO||!GEO.cities){ el.style.display='none'; return; } const t=GEOT[LANG]||GEOT.en; $('geoH').textContent=t.h; $('geoSub').textContent=t.sub; $('geoNote').textContent=t.note;
  const svg=$('geoSvg'), map=$('geoMap'), tip=$('geoTip'); svg.style.setProperty('--asp',(GEO.W/GEO.H).toFixed(3)); if(!GZ){ const asp=geoAsp(); const w=Math.max(GEO.W, GEO.H/asp); GZ={x:(GEO.W-w)/2,y:(GEO.H-w*asp)/2,w:w,h:w*asp}; }
  svg.innerHTML=`<g class="land">${GEO.host?`<path class="host" d="${GEO.host.d}"/>`:''}${GEO.neigh.map(n=>`<path class="nb${n.kind==='state'?' st':''}" d="${n.d}"><title>${esc(n.n)}</title></path>`).join('')}<path class="co" d="${GEO.country.d}"/></g><g class="cities"></g><g class="pois"></g>`;
  geoApply(); geoFoci(); geoSide();
  map.querySelectorAll('.geo-ctl button').forEach(b=>b.onclick=()=>{ const z=b.dataset.z; if(z==='reset') geoReset(); else geoZoomBy(z==='in'?1.6:1/1.6); });
  if(!map.dataset.bound){ map.dataset.bound='1'; const ptr=new Map(); let drag=null, pinch=null;
    const toMap=(cx,cy)=>{ const r=svg.getBoundingClientRect(); return [GZ.x+(cx-r.left)/r.width*GZ.w, GZ.y+(cy-r.top)/r.height*GZ.h]; };
    map.addEventListener('wheel',ev=>{ ev.preventDefault(); const [mx,my]=toMap(ev.clientX,ev.clientY); geoZoomBy(ev.deltaY<0?1.25:1/1.25,mx,my); },{passive:false});
    map.addEventListener('pointerdown',ev=>{ if(ev.target.closest('button')||ev.target.closest('.tip')) return; ptr.set(ev.pointerId,[ev.clientX,ev.clientY]); map.setPointerCapture(ev.pointerId); if(ptr.size===1){ drag={x:ev.clientX,y:ev.clientY,z:{...GZ},moved:false,t:ev.target}; } else if(ptr.size===2){ const a=[...ptr.values()]; pinch={d:Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]),z:{...GZ},c:[(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2]}; drag=null; } });
    map.addEventListener('pointermove',ev=>{ if(!ptr.has(ev.pointerId)) return; ptr.set(ev.pointerId,[ev.clientX,ev.clientY]); const r=svg.getBoundingClientRect();
      if(pinch&&ptr.size===2){ const a=[...ptr.values()]; const d=Math.hypot(a[0][0]-a[1][0],a[0][1]-a[1][1]); const k=Math.min(4,Math.max(0.25,pinch.d/Math.max(1,d))); const [mx,my]=[pinch.z.x+(pinch.c[0]-r.left)/r.width*pinch.z.w, pinch.z.y+(pinch.c[1]-r.top)/r.height*pinch.z.h]; const nw=Math.min(GEO.W*1.4,Math.max(GEO.W*0.03,pinch.z.w*k)); const kk=nw/pinch.z.w; GZ={x:mx-(mx-pinch.z.x)*kk,y:my-(my-pinch.z.y)*kk,w:nw,h:pinch.z.h*kk}; geoApply(); return; }
      if(drag){ const dx=(ev.clientX-drag.x)/r.width*drag.z.w, dy=(ev.clientY-drag.y)/r.height*drag.z.h; if(Math.abs(ev.clientX-drag.x)+Math.abs(ev.clientY-drag.y)>3){ drag.moved=true; svg.classList.add('drag'); } GZ={x:drag.z.x-dx,y:drag.z.y-dy,w:drag.z.w,h:drag.z.h}; svg.setAttribute('viewBox',`${GZ.x.toFixed(1)} ${GZ.y.toFixed(1)} ${GZ.w.toFixed(1)} ${GZ.h.toFixed(1)}`); } });
    const up=ev=>{ ptr.delete(ev.pointerId); if(ptr.size<2) pinch=null; if(ptr.size===0){ if(drag&&drag.moved){ GFOCUS=null; geoFoci(); geoApply(); } else if(drag) geoTap(drag.t,ev); drag=null; svg.classList.remove('drag'); } };
    map.addEventListener('pointerup',up); map.addEventListener('pointercancel',up); map.addEventListener('pointerleave',ev=>{ if(ptr.size===0) hide(); });
    let rt=null; window.addEventListener('resize',()=>{ clearTimeout(rt); rt=setTimeout(()=>{ if(GFOCUS===null) geoReset(); else geoApply(); },150); }); }
}
"""
