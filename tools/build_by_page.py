import json, re
d=json.load(open('data/radar_by.json'))
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import news_rewords; news_rewords.check(d['news'], 'build'); news_rewords.check(d['events'], 'build events')  # radars never name persons
from geo_block import GEO_CSS, GEO_HTML, GEO_JS   # geographic map at the top of the Overview (data/geo.json from the radar-builder's gen_geo.mjs)
if os.path.exists('data/geo.json'): d['geo']=json.load(open('data/geo.json',encoding='utf-8'))
# ---- v2 data (global/tools/rollout_region.py copies them into data/): gap, facilities, money, what-if, diff, Chips Act footprint ----
for _k, _f in (('gap', 'gap.json'), ('facilities', 'facilities.json'), ('money', 'money.json'), ('whatif', 'whatif.json'), ('diff', 'diff.json')):
    if os.path.exists('data/' + _f): d[_k] = json.load(open('data/' + _f, encoding='utf-8'))
if os.path.exists('data/chipsact.json'): d['meta']['chipsactBlock'] = json.load(open('data/chipsact.json', encoding='utf-8'))   # page block (meta.chipsact stays the flat summary read by the hub)
# ---- lede as in the country radars: first sentence + Google Maps/Earth sentence; the methodological rest behind the "i" (meta.ledeNote) ----
import re as _re
_GS = {"cs": "Odkazy Google Maps a Google Earth vedou na sídlo každé organizace.", "en": "Google Maps and Google Earth links lead to each organisation's site.", "de": "Google-Maps- und Google-Earth-Links führen zum Sitz jeder Organisation."}
if not d['meta'].get('ledeNote'):
    _note = {}
    for _l, _t in list(d['meta']['lede'].items()):
        _m = _re.match(r'(.+?[.!?])\s+(.*)$', _t, _re.S)
        if _m: d['meta']['lede'][_l] = _m.group(1) + ' ' + _GS.get(_l, _GS['en']); _note[_l] = _m.group(2)
    d['meta']['ledeNote'] = _note
L=open('tools/template.html',encoding='utf-8').read().split('\n')
def idx(prefix,start=0):
    for i in range(start,len(L)):
        if L[i].startswith(prefix): return i
    raise SystemExit('missing '+prefix)
ics,ien,ide=idx('  cs: {'),idx('  en: {'),idx('  de: {')
ABOUT={'cs':[
 ['Co radar sleduje','Veřejné aktivity firem a institucí bavorského polovodičového ekosystému: nové produkty a technologie, finanční výsledky, investice a akvizice, projekty, veletrhy a konference, partnerství, ocenění a změny ve vedení. Pracovní náhled připravil CNSC jako druhý regionální radar po Sasku; předpokládaným partnerem je Bavarian Chips Alliance (Bayern Innovativ).'],
 ['Odkud data pocházejí','Seznam organizací vznikl rešerší CNSC ve veřejných zdrojích v pěti dávkách (firemní weby, tisk, rejstříky), doplněnou o ekonomické údaje ze čtyř dávek (výroční zprávy, 10-K/IR, Bundesanzeiger, obchodní rejstřík; označeno verified / estimated) a o 120 událostí z října–listopadu 2026 s přímými odkazy na zdroj. Zařazení do segmentů taxonomie CNSC je pracovní a čeká na ověření s bavorskými partnery.'],
 ['Jak číst radar','Výseče jsou segmenty hodnotového řetězce, prstence čerstvost: tento týden (do 7 dnů) a tento měsíc (8–31 dnů). Stupeň říká jen to, kdy jsme naposledy zaznamenali veřejnou aktivitu; není to hodnocení firmy. Karta organizace ukazuje profil, produkty a služby, ekonomické údaje (právní forma, zaměstnanci, obrat) a odkazy; filtr Segment v záložce Firmy vybírá jednotlivé kódy taxonomie.'],
 ['Stav náhledu','Aktivity pokrývají říjen–listopad 2026 a pocházejí z firemních newsroomů a tiskových zpráv a z veletrhů electronica 2026 a SEMICON Europa 2026 v Mnichově (10.–13. 11. 2026); u každé zprávy je uveden zdroj a odkaz. Nejde zatím o průběžný týdenní sběr – ten začne po dohodě s partnerem. Ekonomické údaje jsou orientační, převzaté z veřejných zdrojů v podobě, jak je uvádí rešerše. Členství: u každé organizace je uvedeno, zda je ve veřejném Kompetenzatlasu Bavarian Chips Alliance (Bayern Innovativ) označena jako Partner, zda je v něm jen uvedena, nebo zda v něm není (pak pochází jen z rešerše CNSC; na mapě čárkovaný rámeček). Účast v IPCEI ME (2018) a IPCEI ME/CT (2023) vychází ze seznamu německých účastníků v tiskovém materiálu BMWK z 18. 9. 2023 včetně uvedených pracovišť; u subjektů s pracovišti mimo Bavorsko je to vyznačeno. Účastníci IPCEI AST (38 německých projektů vybraných BMWE 19. 3. 2026) dosud nebyli zveřejněni, proto nejsou zobrazeni.'],
 ['Co tu není','Interní informace klastrů, obchodně citlivé údaje firem a osobní údaje kontaktních osob. Radar pracuje jen s veřejnými informacemi. Opravy a doplnění: info@semicz.cz, předmět „Radar Bavorsko“.']],
'de':[
 ['Was der Radar erfasst','Öffentliche Aktivitäten von Unternehmen und Instituten des bayerischen Halbleiter-Ökosystems: neue Produkte und Technologien, Finanzergebnisse, Investitionen und Übernahmen, Projekte, Messen und Konferenzen, Partnerschaften, Auszeichnungen und Führungswechsel. Die Arbeitsvorschau hat CNSC als zweiten Regionalradar nach Sachsen erstellt; als Partner ist die Bavarian Chips Alliance (Bayern Innovativ) vorgesehen.'],
 ['Woher die Daten stammen','Die Liste der Organisationen entstand durch CNSC-Recherchen in öffentlichen Quellen in fünf Chargen (Unternehmenswebsites, Presse, Register), ergänzt um Wirtschaftsdaten aus vier Chargen (Geschäftsberichte, 10-K/IR, Bundesanzeiger, Handelsregister; gekennzeichnet als verified / estimated) und um 120 Ereignisse aus Oktober–November 2026 mit Direktlinks zur Quelle. Die Zuordnung zu den Segmenten der CNSC-Taxonomie ist vorläufig und wartet auf die Prüfung mit bayerischen Partnern.'],
 ['Wie der Radar zu lesen ist','Die Sektoren sind Segmente der Wertschöpfungskette, die Ringe zeigen die Aktualität: diese Woche (bis 7 Tage) und diesen Monat (8–31 Tage). Die Stufe sagt nur, wann wir zuletzt eine öffentliche Aktivität erfasst haben; sie ist keine Bewertung des Unternehmens. Die Organisationskarte zeigt Profil, Produkte und Dienstleistungen, Wirtschaftsdaten (Rechtsform, Beschäftigte, Umsatz) und Links; der Filter Segment im Reiter Unternehmen wählt einzelne Taxonomie-Codes aus.'],
 ['Stand der Vorschau','Die Aktivitäten decken Oktober–November 2026 ab und stammen aus Unternehmens-Newsrooms und Pressemitteilungen sowie von den Messen electronica 2026 und SEMICON Europa 2026 in München (10.–13. 11. 2026); zu jeder Meldung sind Quelle und Link angegeben. Es handelt sich noch nicht um eine laufende wöchentliche Erfassung – diese beginnt nach Abstimmung mit dem Partner. Die Wirtschaftsdaten sind Richtwerte aus öffentlichen Quellen, so wie die Recherche sie angibt. Mitgliedschaft: Bei jeder Organisation ist angegeben, ob sie im öffentlichen Kompetenzatlas der Bavarian Chips Alliance (Bayern Innovativ) als Partner gekennzeichnet ist, dort nur gelistet ist oder nicht enthalten ist (dann stammt sie allein aus der CNSC-Recherche; auf der Karte gestrichelter Rahmen). Die Beteiligung an IPCEI ME (2018) und IPCEI ME/KT (2023) folgt der Liste der deutschen Teilnehmer im BMWK-Pressepapier vom 18. 9. 2023 samt genannten Standorten; Rechtsträger mit Standorten außerhalb Bayerns sind entsprechend markiert. Die Teilnehmer des IPCEI AST (38 deutsche Projekte, vom BMWE am 19. 3. 2026 ausgewählt) sind noch nicht veröffentlicht und daher nicht dargestellt.'],
 ['Was hier nicht steht','Interne Informationen der Cluster, geschäftlich sensible Unternehmensdaten und personenbezogene Daten von Ansprechpartnern. Der Radar arbeitet ausschließlich mit öffentlichen Informationen. Korrekturen und Ergänzungen: info@semicz.cz, Betreff „Radar Bayern“.']],
'en':[
 ['What the radar tracks','Public activities of companies and institutes in the Bavarian semiconductor ecosystem: new products and technologies, financial results, investments and acquisitions, projects, trade fairs and conferences, partnerships, awards and leadership changes. The working preview was prepared by CNSC as the second regional radar after Saxony; the intended partner is the Bavarian Chips Alliance (Bayern Innovativ).'],
 ['Where the data comes from','The organisation list was built by CNSC research in public sources in five batches (company websites, press, registers), complemented by economic data from four batches (annual reports, 10-K/IR filings, Bundesanzeiger, commercial register; marked verified / estimated) and by 120 events from October–November 2026 with direct links to the source. Classification into CNSC taxonomy segments is provisional and awaits review with Bavarian partners.'],
 ['How to read the radar','Sectors are value-chain segments, rings show freshness: this week (up to 7 days) and this month (8–31 days). The level only says when we last recorded public activity; it is not a rating of the company. The organisation card shows the profile, products and services, economic data (legal form, employees, revenue) and links; the Segment filter in the Companies tab selects individual taxonomy codes.'],
 ['Status of the preview','Activities cover October–November 2026 and come from company newsrooms and press releases and from the electronica 2026 and SEMICON Europa 2026 trade fairs in Munich (10–13 Nov 2026); each item carries its source and link. This is not yet a continuous weekly collection – that starts once agreed with the partner. Economic data are indicative, taken from public sources as stated by the research. Membership: each organisation shows whether the public Bavarian Chips Alliance competence map (Bayern Innovativ) tags it as a Partner, merely lists it, or does not include it (then it comes from CNSC research only; dashed border on the map). Participation in IPCEI ME (2018) and IPCEI ME/CT (2023) follows the list of German participants in the BMWK press paper of 18 Sept 2023 including the sites named there; legal entities whose sites are outside Bavaria are marked accordingly. IPCEI AST participants (38 German projects selected by BMWE on 19 March 2026) have not been published and are therefore not shown.'],
 ['What is not here','Internal cluster information, commercially sensitive company data and personal data of contact persons. The radar works with public information only. Corrections and additions: info@semicz.cz, subject “Radar Bavaria”.']]}
CS=[('Radar aktivit členů','Radar hodnotového řetězce'),('členů klastru','organizací bavorského ekosystému'),('v 8 segmentech hodnotového řetězce','v 10 segmentech hodnotového řetězce'),('každý bod je jeden člen s','každý bod je jedna firma s'),('jeden člen; popisek','jedna firma; popisek'),('zatím žádný člen','zatím žádná firma'),('firemní stránky členů na LinkedIn, weby členů, semicz.cz; stupeň není hodnocení člena','firemní newsroomy a tiskové zprávy, veletrhy electronica a SEMICON Europa 2026; stupeň není hodnocení firmy'),('Kmenová data z katalogu klastru a semicz.cz.','Kmenová data z rešerše CNSC ve veřejných zdrojích; zařazení čeká na ověření s bavorskými partnery.'),('Členové','Firmy'),('členové','firmy'),('členů','firem'),('člena','firmy'),('členy','firmy'),('členech','firmách'),('člen ','firma '),('člen','firma')]
EN=[('Member Activity Radar','Semiconductor Value Chain Radar'),('Member activity radar','Value chain radar'),('cluster members','organisations in the Bavarian ecosystem'),('in 8 value-chain segments','in 10 value-chain segments'),('members’ LinkedIn company pages, member websites, semicz.cz; the level is not a rating of the member','company newsrooms and press releases, the electronica and SEMICON Europa 2026 trade fairs; the level is not a rating of the company'),('Master data from the cluster catalogue and semicz.cz.','Master data from CNSC research in public sources; segments await review with Bavarian partners.'),('Members','Companies'),('members','companies'),('Member','Company'),('member','company')]
DE=[('Radar der Mitgliederaktivitäten','Radar der Halbleiter-Wertschöpfungskette'),('Clustermitglieder','Organisationen im bayerischen Ökosystem'),('in 8 Segmenten der Wertschöpfungskette','in 10 Segmenten der Wertschöpfungskette'),('jeder Punkt ist ein Mitglied mit','jeder Punkt ist ein Unternehmen mit'),('ein Mitglied; ','ein Unternehmen; '),('noch kein Mitglied','noch kein Unternehmen'),('Stammdaten aus dem Clusterkatalog und semicz.cz.','Stammdaten aus CNSC-Recherche in öffentlichen Quellen; die Zuordnung wartet auf die Prüfung mit bayerischen Partnern.'),('LinkedIn-Unternehmensseiten und Websites der Mitglieder, semicz.cz; die Stufe ist keine Bewertung des Mitglieds','Unternehmens-Newsrooms und Pressemitteilungen, Messen electronica und SEMICON Europa 2026; die Stufe ist keine Bewertung des Unternehmens'),('Mitgliedern','Unternehmen'),('Mitglieder','Unternehmen'),('Mitglieds','Unternehmens'),('Mitglied','Unternehmen')]
def patch(a,b,pairs,lang):
    ia=next(i for i in range(a,b) if L[i].lstrip().startswith('about:['))
    ib=next(i for i in range(ia,b+1) if L[i].lstrip().startswith(']}'))
    for i in range(a,ia):
        def rep(m):
            s=m.group(0)
            for x,y in pairs: s=s.replace(x,y)
            return s
        L[i]=re.sub(r"'(?:[^'\\]|\\.)*'",rep,L[i])
        L[i]=re.sub(r"tabs:\[('[^']*'),('[^']*'),('[^']*'),('[^']*'),('[^']*'),('[^']*')\]",r"tabs:[\1,\2,\3,\5,\6]",L[i])
    js="       about:[\n"+",\n".join("        "+json.dumps(x,ensure_ascii=False) for x in ABOUT[lang])+"\n"
    return ia,ib,js
ia,ib,js=patch(ide,idx('  nl: {'),DE,'de'); L[ia:ib]=[js.rstrip('\n')]
ia,ib,js=patch(ien,ide,EN,'en'); L[ia:ib]=[js.rstrip('\n')]
ia,ib,js=patch(ics,idx('  en: {'),CS,'cs'); L[ia:ib]=[js.rstrip('\n')]
T='\n'.join(L)
rep=[("<title>CNSC Member Activity Radar</title>","<title>Semiconductor Value Chain Radar – Bavaria preview</title>"),
("localStorage.getItem('cnsc-radar-lang'); if (['en','de','zh','nl'].includes(_l))","localStorage.getItem('by-radar-lang'); if (['en','cs'].includes(_l))"),
("if (['en','de','zh','nl'].includes(_h0))","if (['en','cs'].includes(_h0))"),
("[['cs','CZ'],['en','EN'],['de','DE'],['nl','NL'],['zh','中文']]","[['de','DE'],['en','EN'],['cs','CZ']]"),
("['cs','en','de','nl','zh'].forEach","['de','en','cs'].forEach"),
("['overview','news','members','centres','events','about']","['overview','map','news','members','events','about']"),
("if (['news','members','centres','events','about'].includes(hash))","if (['map','news','members','centres','events','about'].includes(hash))"),
("subject=CNSC%20Radar%20%E2%80%93%20zp%C4%9Btn%C3%A1%20vazba","subject=Radar%20hodnotov%C3%A9ho%20%C5%99et%C4%9Bzce%20%E2%80%93%20zp%C4%9Btn%C3%A1%20vazba")]
for a,b in rep:
    assert a in T, a[:60]
    T=T.replace(a,b)
T=T.replace("'cnsc-radar-lang'","'by-radar-lang'")
assert "let LANG = 'cs'" in T
T=T.replace("let LANG = 'cs'","let LANG = 'de'",1)
assert '</style>' in T
T=T.replace('</style>',':root{--seg-software:var(--seg-apps);--seg-metrology:var(--seg-test);--seg-subsystems:var(--seg-eco);--seg-distribution:var(--seg-research);--seg-downstream:#64748B;--seg-ecosystem:#0891B2}\n</style>',1)

CARD='<div class="card" id="member-${m.id}"'
assert CARD in T
T=T.replace(CARD,'<div class="card" data-cc="${esc(m.code||\'\')}" id="member-${m.id}"')
JS="""
;(function(){
  let CC='';
  function apply(){
    document.querySelectorAll('#memberList .card').forEach(c=>{const v=c.dataset.cc||'';c.style.display=(!CC||v===CC||(CC==='2.4'&&v.startsWith('2.4')))?'':'none';});
    document.querySelectorAll('#memberList .stage').forEach(s=>{const n=[...s.querySelectorAll('.card')].filter(c=>c.style.display!=='none').length;s.style.display=n?'':'none';const sc=s.querySelector('.sc');if(sc&&sc.textContent!==String(n))sc.textContent=n;});
  }
  function ui(){
    const list=$('memberList');if(!list)return;
    let bar=$('ccBar');if(!bar){bar=document.createElement('div');bar.id='ccBar';bar.style.cssText='margin:0 0 14px;font:500 14px Inter,sans-serif';list.parentNode.insertBefore(bar,list);}
    const en=LANG==='en';
    const codes={};D.members.forEach(m=>{codes[m.code]=(codes[m.code]||0)+1});
    const order=Object.keys(codes).sort((a,b)=>a.localeCompare(b,undefined,{numeric:true}));
    const nm=c=>{const m=D.members.find(x=>x.code===c);const t=(m?(LANG==='de'?m.de:en?m.en:m.cs):'').replace(/^[^ ]+ /,'').split('. ')[0].replace(/\\.$/,'');return c+' '+t;};
    bar.innerHTML='<label>'+(en?'Segment: ':'Segment: ')+'<select id="ccSel" style="font:inherit;padding:6px 10px;border-radius:8px;border:1px solid var(--line);background:transparent;color:inherit;max-width:100%"><option value="">'+(LANG==='de'?'Alle':en?'All':'Všechny')+' ('+D.members.length+')</option><option value="2.4"'+(CC==='2.4'?' selected':'')+'>2.4 '+(LANG==='de'?'Subsysteme und Komponenten (alle)':en?'Subsystems and components (all)':'Subsystémy a komponenty (vše)')+' ('+order.filter(c=>c.startsWith('2.4')).reduce((a,c)=>a+codes[c],0)+')</option>'+order.map(c=>'<option value="'+c+'"'+(c===CC?' selected':'')+'>'+esc(nm(c))+' ('+codes[c]+')</option>').join('')+'</select></label>';
    $('ccSel').onchange=e=>{CC=e.target.value;apply();};
    apply();
  }
  const ml=$('memberList');
  if(ml){new MutationObserver(()=>ui()).observe(ml,{childList:true});ui();}
})();
"""
k=T.rindex('</script>')
T=T[:k]+JS+T[k:]
dump=lambda v: json.dumps(v,ensure_ascii=False)
parts=[];keys=list(d.keys())
for i,k in enumerate(keys):
    v=d[k];end=',' if i<len(keys)-1 else ''
    if isinstance(v,list): parts.append(f'  {dump(k)}: [\n'+',\n'.join(f'    {dump(x)}' for x in v)+f'\n  ]{end}')
    else: parts.append(f'  {dump(k)}: {dump(v)}{end}')
body=('{\n'+'\n'.join(parts)+'\n}').replace('</','<\\/')

# ---- German text for news, events and cards ----
for a,c in [("L({cs: n.cs, en: n.en})","L({cs:n.cs,en:n.en,de:n.de})"),("L({cs:m.cs,en:m.en})","L({cs:m.cs,en:m.en,de:m.de})"),("L({cs:e.cs, en:e.en})","L({cs:e.cs,en:e.en,de:e.de})"),("L({cs:n.cs,en:n.en})","L({cs:n.cs,en:n.en,de:n.de})")]:
    assert a in T, a
    T=T.replace(a,c)
# ---- Silicon Saxony membership badge on cards ----
OLD_P0="`<p>${esc(L({cs:m.cs,en:m.en,de:m.de}))}</p>`"
assert OLD_P0 in T
T=T.replace(OLD_P0,"`<p>${esc(L({cs:m.cs,en:m.en,de:m.de}))}</p>` + `<div class=\"ssm\">${bcaChip(m)}${m.verified?'':`<span class=\"chip unv\" title=\"${({cs:'organizace zatím bez firemního profilu – jen ekonomické údaje z rešerše',en:'organisation without a company profile yet – economic data only',de:'Organisation noch ohne Unternehmensprofil – nur Wirtschaftsdaten aus der Recherche'})[LANG]}\">? ${({cs:'bez profilu',en:'no profile yet',de:'ohne Profil'})[LANG]}</span>`}${m.conf==='high'?'':`<span class=\"chip cf ${m.conf==='uncertain'?'lo':'md'}\">${({cs:{'to verify':'zařazení ověřit','uncertain':'zařazení nejisté'},en:{'to verify':'segment to verify','uncertain':'segment uncertain'},de:{'to verify':'Zuordnung zu prüfen','uncertain':'Zuordnung unsicher'}})[LANG][m.conf]||''}</span>`}</div>`",1)
T=T.replace("</style>",".ssm{margin:0 0 2px}.chip.mem{color:var(--muted)}.chip.nonmem{border:1px dashed var(--muted);color:var(--muted);background:transparent}.vc-chip.nonmem{border-style:dashed}.chip.unv{color:var(--muted);border:1px dotted var(--muted);background:transparent;margin-left:4px}.chip.cf{margin-left:4px;background:var(--warn-bg);color:var(--warn);border:1px solid var(--warn)}.chip.cf.lo{background:var(--bad-bg,#fde8e8);color:var(--bad,#b42318);border-color:var(--bad,#b42318)}.vc-chip .unvm{opacity:.6;font-weight:700;margin-left:3px}\n</style>",1)
# ---- IPCEI badges on member cards ----
OLD_P="`<p>${esc(L({cs:m.cs,en:m.en,de:m.de}))}</p>`"
assert OLD_P in T
T=T.replace(OLD_P,"`<p>${esc(L({cs:m.cs,en:m.en,de:m.de}))}</p>` + ((m.ipcei||[]).length ? `<div class=\"ipc\">${m.ipcei.map(x=>`<a class=\"chip ipc\" href=\"${esc(x.u)}\" target=\"_blank\" rel=\"noopener\" title=\"${esc(x.s)}\">IPCEI ${esc(x.p)} ${x.y}${x.by===false?' · '+({cs:'mimo Bavorsko',en:'outside Bavaria',de:'außerhalb Bayerns'})[LANG]:''} ↗</a>`).join('')}</div>` : '') + (m.eco ? ecoHtml(m) : '')",1)
ECO_JS=r"""
const ECOT={cs:{h:'Ekonomické údaje',legal:'Forma',eb:'Zam. BY/DE',eg:'Zam. celkem',rev:'Obrat',full:{legal:'Právní forma a vlastnictví',eb:'Zaměstnanci v Bavorsku / Německu',eg:'Zaměstnanci celkem (skupina)',rev:'Obrat nebo rozpočet (poslední FY)'},rel:{verified:'ověřeno',estimated:'odhad',mixed:'ověřeno / odhad'},src:'Zdroj'},
 en:{h:'Economic data',legal:'Legal form',eb:'Staff BY/DE',eg:'Staff total',rev:'Revenue',full:{legal:'Legal form and ownership',eb:'Employees in Bavaria / Germany',eg:'Employees total (group)',rev:'Revenue or budget (last FY)'},rel:{verified:'verified',estimated:'estimated',mixed:'verified / estimated'},src:'Source'},
 de:{h:'Wirtschaftsdaten',legal:'Rechtsform',eb:'MA BY/DE',eg:'MA gesamt',rev:'Umsatz',full:{legal:'Rechtsform und Eigentümer',eb:'Mitarbeitende in Bayern / Deutschland',eg:'Mitarbeitende gesamt (Konzern)',rev:'Umsatz oder Budget (letztes GJ)'},rel:{verified:'verifiziert',estimated:'geschätzt',mixed:'verifiziert / geschätzt'},src:'Quelle'}};
function ecoHtml(m){ const t=ECOT[LANG]||ECOT.en; const e=m.eco; const v=o=>o?(o[LANG]||o.en||o.cs||''):''; const rows=[[t.legal,v(e.legal),t.full.legal],[t.eb,v(e.emp_by),t.full.eb],[t.eg,v(e.emp_g),t.full.eg],[t.rev,v(e.rev),t.full.rev]].filter(x=>x[1]);
  if(!rows.length) return ''; const rel=e.rel?`<span class="chip eco-rel ${esc(e.rel)}">${esc(t.rel[e.rel]||e.rel)}</span>`:'';
  return `<details class="eco"><summary>${esc(t.h)} ${rel}</summary><dl>${rows.map(x=>`<dt title="${esc(x[2])}">${esc(x[0])}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>${LANG==='cs'&&e.note?`<p class="eco-src"><span>${esc(t.src)} (rešerše CNSC):</span> ${esc(e.note)}</p>`:''}</details>`; }
"""
T=T.replace("function renderAll() {",ECO_JS+"function renderAll() {",1)
T=T.replace("</style>",".eco{margin:4px 0 6px;font-size:12.5px}.eco summary{cursor:pointer;color:var(--accent);font-weight:600;list-style:none}.eco summary::before{content:'+ ';}.eco[open] summary::before{content:'– ';}.eco dl{display:grid;grid-template-columns:6.4em minmax(0,1fr);gap:3px 8px;margin:6px 0 0;align-items:start}.eco dt{color:var(--muted);line-height:1.3}.eco dd{margin:0;min-width:0;overflow-wrap:anywhere;line-height:1.3;font-variant-numeric:tabular-nums}.eco-src{margin:6px 0 0;color:var(--muted);font-size:11.5px;line-height:1.35}.eco-src span{font-weight:600}.chip.eco-rel{margin-left:6px;font-weight:500}.chip.eco-rel.verified{color:var(--ok,#1a7f37);border:1px solid var(--ok,#1a7f37);background:transparent}.chip.eco-rel.estimated,.chip.eco-rel.mixed{color:var(--warn);border:1px solid var(--warn);background:transparent}\n</style>",1)
T=T.replace("</style>",".ipc{display:flex;flex-wrap:wrap;gap:4px;margin:2px 0 4px}.chip.ipc{background:var(--warn-bg);color:var(--warn);border:1px solid var(--warn);font-weight:600}.chip.ipc:hover{text-decoration:underline}\n</style>",1)
# ---- clickable organisation names in the overview level boxes ----
OLD_WHO="const who = D.members.filter(m => ringOf(m.id) === r.n).map(m => m.short);"
assert OLD_WHO in T
T=T.replace(OLD_WHO,"const who = D.members.filter(m => ringOf(m.id) === r.n).sort((a,b)=>a.short.localeCompare(b.short)).map(m => `<a href=\"#member-${esc(m.id)}\" data-go=\"${esc(m.id)}\" class=\"wk\" title=\"${esc(m.n)}\">${esc(m.short)}</a>`);",1)
OLD_KEY="  $('seglist').innerHTML = '';\n}"
assert OLD_KEY in T
T=T.replace(OLD_KEY,"  $('seglist').innerHTML = '';\n  $('key').querySelectorAll('[data-go]').forEach(a => a.onclick = e => { e.preventDefault(); goMember(a.dataset.go); });\n}",1)
T=T.replace("</style>",".rk .w a.wk{color:inherit;text-decoration:none;border-bottom:1px dotted var(--line2)}.rk .w a.wk:hover{color:var(--accent);border-bottom-color:var(--accent)}\n</style>",1)
# ---- clickable source chips (LinkedIn page / YouTube channel / episode) ----
OLD_SRC="if (n.src && srcById[n.src]) h += `<span class=\"chip src\">${esc(L(srcById[n.src]))}</span>`;"
assert OLD_SRC in T
NEW_SRC="if (n.src && srcById[n.src]) { const m0 = ms[0]; let href = ''; if (n.src === 'linkedin' && m0 && m0.li) href = 'https://www.linkedin.com/' + m0.li + '/'; else if (n.src === 'youtube' && m0 && m0.yt) href = 'https://www.youtube.com/channel/' + m0.yt; else if (n.u) href = n.u; h += href ? `<a class=\"chip src\" href=\"${esc(href)}\" target=\"_blank\" rel=\"noopener\" title=\"${esc(href)}\">${esc(L(srcById[n.src]))} ↗</a>` : `<span class=\"chip src\">${esc(L(srcById[n.src]))}</span>`; }"
T=T.replace(OLD_SRC,NEW_SRC,1)
T=T.replace("</style>",".chip.src[href]{cursor:pointer}.chip.src[href]:hover{text-decoration:underline}\n</style>",1)
# ---- YouTube link on member cards ----
OLD_LI="m.li ? `<a href=\"https://www.linkedin.com/${esc(m.li)}/\" target=\"_blank\" rel=\"noopener\">${esc(t.li)} ↗</a>` : ''"
assert OLD_LI in T
T=T.replace(OLD_LI,OLD_LI+", m.yt ? `<a href=\"https://www.youtube.com/channel/${esc(m.yt)}\" target=\"_blank\" rel=\"noopener\">YouTube ↗</a>` : ''",1)

# ---- radar label placement without overlaps ----
a=T.index("  // labels: horizontal text next to the dot;")
z=T.index("  labels.forEach(l => {")
NEW_LABELS=r"""  // labels: greedy placement without overlaps (candidates around the dot; obstacles = other dots, placed labels, sector labels, canvas edge), then a repair pass
  const LH = 17;
  const _cv = document.createElement('canvas').getContext('2d'); _cv.font = '600 14px Inter, sans-serif';
  const tw = s => { try { return Math.max(_cv.measureText(s).width, s.length * 6.9) + 8; } catch (e) { return s.length * 7.8 + 8; } };
  const secRects = segs.map(s => { const [a0, a1] = span[s.id]; const m = (a0 + a1) / 2, lr = R[2] + 18, x = C + lr * Math.cos(m), y = CY + lr * Math.sin(m); const anc = Math.abs(Math.cos(m)) < .25 ? 'middle' : (Math.cos(m) > 0 ? 'start' : 'end'); const yoff = Math.abs(Math.cos(m)) < .25 ? (Math.sin(m) < 0 ? -8 : 18) : 6; const w = (s.code + ' ' + L(s)).length * 9.4; const x0 = anc === 'start' ? x : anc === 'end' ? x - w : x - w / 2; return {x0, x1: x0 + w, y0: y + yoff - 17, y1: y + yoff + 5}; });
  const dotRects = dots.map(d => ({x0: d.x - 11, x1: d.x + 11, y0: d.y - 11, y1: d.y + 11, d}));
  const hit = (r, q) => !(r.x1 <= q.x0 || q.x1 <= r.x0 || r.y1 <= q.y0 || q.y1 <= r.y0);
  const candsFor = (d, wide) => {
    // candidates on rings around the dot: 12 directions x distances; outward side first, then the rest; the wide set reaches further (leader line is drawn)
    const ang0 = Math.atan2(d.y - CY, d.x - C);
    const dists = wide ? [14, 24, 36, 50, 66, 84, 104, 126, 150, 176, 204] : [14, 24, 36];
    const nd = wide ? 24 : 12;
    const c = [];
    dists.forEach(r => {
      const dirs = [];
      for (let k = 0; k < nd; k++) dirs.push(k * 2 * Math.PI / nd);
      dirs.sort((a, b) => Math.abs(Math.atan2(Math.sin(a - ang0), Math.cos(a - ang0))) - Math.abs(Math.atan2(Math.sin(b - ang0), Math.cos(b - ang0))));
      dirs.forEach(a => {
        const cx = Math.cos(a), sy = Math.sin(a);
        const anc = cx > 0.35 ? 'start' : cx < -0.35 ? 'end' : 'middle';
        const dx = cx * r, dy = sy * r + (anc === 'middle' ? (sy < 0 ? -4 : 12) : 5);
        c.push({dx, dy, anc});
      });
    });
    return c;
  };
  const rectOf = (d, c, w) => { const x = d.x + c.dx, y = d.y + c.dy; const x0 = c.anc === 'start' ? x : c.anc === 'end' ? x - w : x - w / 2; return {x0: x0 - 2, x1: x0 + w + 2, y0: y - 14.5, y1: y + 5.5, x, y}; };
  const inBounds = r => r.x0 >= 2 && r.x1 <= W - 2 && r.y0 >= 2 && r.y1 <= H - 2;
  const labels = [];
  const choose = (d, w, others, wide) => {
    let best = null, bestScore = Infinity; const cs = candsFor(d, wide);
    for (let ci = 0; ci < cs.length; ci++) {
      const r = rectOf(d, cs[ci], w); if (!inBounds(r)) continue;
      let bad = 0;
      for (const q of dotRects) if (q.d !== d && hit(r, q)) bad += 4;
      for (const q of others) if (hit(r, q)) bad += 4;
      for (const q of secRects) if (hit(r, q)) bad += 2;
      const score = bad * 1000 + ci;
      if (score < bestScore) { bestScore = score; best = {c: cs[ci], r}; }
      if (bad === 0) break;
    }
    return {best, clash: bestScore >= 1000};
  };
  // dense radars: label only the most relevant dots (top items, financial results/investments, number of items, recency); the rest stay as dots with tooltip
  const nCount = {}, nTop = {}, nFin = {};
  D.news.forEach(n => (n.m || []).forEach(id => { nCount[id] = (nCount[id] || 0) + 1; if (n.top) nTop[id] = 1; if (n.ty === 'finance' || n.ty === 'invest') nFin[id] = 1; }));
  const MAXL = 56;
  const prio = d => (d.ring) * 1000 - (nTop[d.m.id] ? 300 : 0) - (nFin[d.m.id] ? 100 : 0) - Math.min(nCount[d.m.id] || 0, 5) * 20 + Math.hypot(d.x - C, d.y - CY) / 100;
  const order = dots.slice().sort((p, q) => prio(p) - prio(q));
  const labelSet = new Set(order.slice(0, MAXL).map(d => d.m.id));
  const dense = order.length > MAXL;
  order.forEach(d => { if (!labelSet.has(d.m.id)) { labels.push({d, w: 0, r: null, c: null, clash: false, nolabel: true}); return; } const w = tw(d.m.short); const placed = labels.filter(l => l.r).map(l => l.r); let {best, clash} = choose(d, w, placed, false); if (clash) ({best, clash} = choose(d, w, placed, true)); if (clash && dense) { labels.push({d, w: 0, r: null, c: null, clash: false, nolabel: true}); return; } labels.push({d, w, r: best.r, c: best.c, clash}); });
  for (let pass = 0; pass < 6; pass++) {
    let fixedAny = false;
    labels.forEach(l => { if (!l.clash || l.nolabel) return; const others = labels.filter(o => o !== l && o.r).map(o => o.r); const {best, clash} = choose(l.d, l.w, others, true); l.r = best.r; l.c = best.c; l.clash = clash; if (!clash) fixedAny = true; });
    if (!fixedAny) break;
  }
  // last resort: relocate a blocking neighbour label so that the clashing one gets a free spot
  labels.forEach(l => {
    if (!l.clash || l.nolabel) return;
    const cs = candsFor(l.d, true);
    for (const c of cs) {
      const r = rectOf(l.d, c, l.w); if (!inBounds(r)) continue;
      if (dotRects.some(q => q.d !== l.d && hit(r, q))) continue;
      if (secRects.some(q => hit(r, q))) continue;
      const blockers = labels.filter(o => o !== l && o.r && !o.nolabel && hit(r, o.r));
      if (blockers.length !== 1) continue;
      const b = blockers[0];
      const others = labels.filter(o => o !== b && o !== l && o.r).map(o => o.r).concat([r]);
      const alt = choose(b.d, b.w, others, true);
      if (alt.clash) continue;
      b.r = alt.best.r; b.c = alt.best.c; l.r = r; l.c = c; l.clash = false; break;
    }
  });
  labels.forEach(l => { if (l.nolabel) return; l.x = l.r.x; l.y = l.r.y; l.anchor = l.c.anc; l.right = l.c.anc === 'start'; l.moved = Math.hypot(l.c.dx, l.c.dy - 5) > 20; });
  const nUnl = labels.filter(l => l.nolabel).length;
"""
T=T[:a]+NEW_LABELS+T[z:]
OLD_LINE="""    if (Math.abs(l.y - (d.y + 5)) > 7) h += `<line x1="${d.x.toFixed(1)}" y1="${d.y.toFixed(1)}" x2="${(l.x + (l.right ? -3 : 3)).toFixed(1)}" y2="${(l.y - 4).toFixed(1)}" stroke="#5d6677" stroke-width="1"/>`;"""
assert OLD_LINE in T
T=T.replace(OLD_LINE,"""    if (l.moved) { const ex = l.anchor === 'middle' ? l.x : (l.x + (l.anchor === 'start' ? -3 : 3)); const ey = l.y > d.y ? l.y - 12 : l.y + 3; h += `<line x1="${d.x.toFixed(1)}" y1="${d.y.toFixed(1)}" x2="${ex.toFixed(1)}" y2="${ey.toFixed(1)}" stroke="#5d6677" stroke-width="1"/>`; }""")
OLD_TXT="""text-anchor="${l.right ? 'start' : 'end'}" font-size="14" font-weight="600" fill="#eef1f6" font-family="Inter,sans-serif">${esc(d.m.short)}</text></g>`;"""
assert OLD_TXT in T
T=T.replace(OLD_TXT,"""text-anchor="${l.anchor}" font-size="14" font-weight="600" fill="#eef1f6" font-family="Inter,sans-serif">${esc(d.m.short)}</text></g>`;""")
OLD_DRAW="""    if (l.moved) { const ex"""
assert OLD_DRAW in T
T=T.replace(OLD_DRAW,"""    if (l.nolabel) { h += `<circle cx="${d.x.toFixed(1)}" cy="${d.y.toFixed(1)}" r="7" fill="${segColor(d.s.id)}" stroke="#0d121a" stroke-width="2"/></g>`; return; }
    if (l.moved) { const ex""",1)
OLD_END="""  h += '</svg>';
  $('radarSvg').innerHTML = h;"""
assert OLD_END in T
T=T.replace(OLD_END,"""  h += `<text x="12" y="${H - 10}" font-size="14" fill="#8a94a6" font-family="Inter,sans-serif">${esc(({cs:'Najetí myší na bod: poslední zpráva · klik: karta organizace',en:'Hover a dot: latest item · click: organisation card',de:'Mauszeiger auf einen Punkt: letzte Meldung · Klick: Organisationskarte'})[LANG])}</text>`;
  if (nUnl) h += `<text x="10" y="16" font-size="12" fill="#8a94a6" font-family="Inter,sans-serif">${esc(({cs:`Popisky u ${labels.length - nUnl} z ${labels.length} aktivních organizací (priorita: hlavní zprávy, finance, počet zpráv); ostatní body ukážou název po najetí myší`,en:`Labels on ${labels.length - nUnl} of ${labels.length} active organisations (priority: top items, finance, number of items); hover the other dots for the name`,de:`Beschriftung bei ${labels.length - nUnl} von ${labels.length} aktiven Organisationen (Priorität: Top-Meldungen, Finanzen, Anzahl Meldungen); die übrigen Punkte zeigen den Namen beim Überfahren`})[LANG] || '')}</text>`;
  h += '</svg>';
  $('radarSvg').innerHTML = h;""",1)
# ---- search covers the map ----
OLD_RUN="    document.querySelectorAll('nav.tabs button[data-tab]').forEach(b => badge(b.dataset.tab, words.length ? (per[b.dataset.tab] || 0) : 0));"
assert OLD_RUN in T
T=T.replace(OLD_RUN,"""    document.querySelectorAll('#vcmap .vc-chip[data-go]').forEach(b => { if (!words.length){ b.classList.remove('qdim'); return; } const m = memById[b.dataset.go]; const n = m && last[m.id]; const txt = norm(m ? [m.n, m.short, m.city, m.code, m.cs, m.en, m.de, n && n.cs, n && n.en, n && n.de].filter(Boolean).join(' ') : ''); const hit = words.every(w => txt.includes(w)); b.classList.toggle('qdim', !hit); if (hit) per.map = (per.map || 0) + 1; });
    document.querySelectorAll('#vcmap .vc-seg').forEach(s => s.classList.toggle('qhide', !!words.length && !s.querySelector('.vc-chip[data-go]:not(.qdim)')));
    document.querySelectorAll('#vcmap .vc-stage').forEach(s => s.classList.toggle('qhide', !!words.length && !s.querySelector('.vc-seg:not(.qhide)')));
"""+OLD_RUN,1)
T=T.replace("['renderAll', 'renderNews', 'renderRadar'].forEach(wrap);","['renderAll', 'renderNews', 'renderRadar', 'renderMap'].forEach(wrap);",1)
# ---- value-chain map tab ----
T=T.replace("tabs:['Přehled','Novinky',","tabs:['Přehled','Mapa hodnotového řetězce','Novinky',",1)
T=T.replace("tabs:['Overview','News',","tabs:['Overview','Value chain map','News',",1)
T=T.replace("tabs:['Überblick','Meldungen',","tabs:['Überblick','Wertschöpfungskette','Meldungen',",1)
MAP_CSS=""".vcmap{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;align-items:start}
.vc-stage{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px 12px;min-width:0}
.vc-stage.wide{grid-column:1/-1}
.vc-stage h3{margin:0 0 2px;font-size:14px;letter-spacing:.01em}
.vc-stage .vc-n{font:11px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--muted);margin-bottom:8px}
.vc-seg{border-top:1px solid var(--line);padding:8px 0 4px}
.vc-seg:first-of-type{border-top:0}
.vc-seg h4{margin:0 0 6px;font-size:12px;font-weight:600;color:var(--muted);display:flex;justify-content:space-between;gap:8px}
.vc-seg h4 code{font:11px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--accent);margin-right:6px}
.vc-chips{display:flex;flex-wrap:wrap;gap:4px}
.vc-chip{font:12px/1.1 inherit;padding:4px 7px 4px 6px;border:1px solid var(--line);border-left:3px solid var(--c,var(--accent));border-radius:7px;background:transparent;color:inherit;cursor:pointer;max-width:100%;text-align:left}
.vc-chip:hover{background:var(--line)}
.vc-chip.r1{box-shadow:inset 0 0 0 1px var(--ring1);font-weight:600}
.vc-chip.r2{box-shadow:inset 0 0 0 1px var(--ring2)}
.vc-chip .d{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:5px;vertical-align:1px;background:var(--ring4)}
.vc-chip.r1 .d{background:var(--ring1)}.vc-chip.r2 .d{background:var(--ring2)}
.vc-chip .ipcm{font:600 9px/1 inherit;color:var(--warn);border:1px solid var(--warn);border-radius:4px;padding:1px 3px;margin-left:4px;vertical-align:1px}
.vc-stages{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}
.vc-stbtn{font:600 12px/1 inherit;padding:7px 11px;border-radius:999px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}
.vc-stbtn:hover{background:var(--line)}
.vc-stbtn.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.vc-stbtn .n{opacity:.7;margin-left:5px;font-weight:500}
#vcmap .vc-chip.qdim{opacity:.12}
#vcmap .vc-seg.qhide,#vcmap .vc-stage.qhide{display:none}
.vc-flow{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;margin:0 0 12px;color:var(--muted);font-size:12px}
.vc-flow b{color:inherit;font-weight:600}
.vc-legend{display:flex;flex-wrap:wrap;gap:12px;font-size:12px;color:var(--muted);margin:12px 0 0}
.card.hl{outline:2px solid var(--accent);outline-offset:2px}
@media (min-width:1100px){.vcmap{grid-template-columns:repeat(4,1fr)}}
"""
T=T.replace("</style>",MAP_CSS+"</style>",1)
MAP_HTML="""  <section class="panel" id="p-map" role="tabpanel">
    <h2 id="mapH"></h2>
    <p class="sub" id="mapSub"></p>
    <div class="vc-stages" id="vcstages" role="group"></div>
    <div class="vcmap" id="vcmap"></div>
    <div class="vc-legend" id="vclegend"></div>
  </section>
"""
T=T.replace('  <section class="panel" id="p-news" role="tabpanel">',MAP_HTML+'  <section class="panel" id="p-news" role="tabpanel">',1)
MAP_JS=r"""
const MAPT={cs:{h:'Mapa hodnotového řetězce',sub:'Všechny organizace na jednom obrázku, uspořádané podle taxonomie CNSC: sloupce jsou fáze řetězce, boxy segmenty, štítky jednotlivé firmy a instituce. Kliknutím na štítek otevřete kartu organizace. Tečka ukazuje čerstvost poslední veřejné aktivity (tmavá: tento týden, střední: tento měsíc, světlá: starší nebo zatím nesledováno).',legend:['tento týden','tento měsíc','starší nebo zatím nesledováno'],flow:'Tok hodnotového řetězce',ipc:'? = organizace zatím bez firemního profilu (jen ekonomické údaje) · čárkovaný rámeček = není v Kompetenzatlasu Bavarian Chips Alliance (rešerše CNSC) · IPCEI = účast v IPCEI ME / ME-CT s bavorským pracovištěm; podrobnosti na kartě'},
 en:{h:'Value chain map',sub:'All organisations in one picture, arranged by the CNSC taxonomy: columns are stages of the chain, boxes are segments, chips are individual companies and institutes. Click a chip to open the organisation card. The dot shows the freshness of the last public activity (dark: this week, medium: this month, light: older or not yet tracked).',legend:['this week','this month','older or not yet tracked'],flow:'Value chain flow',ipc:'? = organisation without a company profile yet (economic data only) · dashed border = not in the Bavarian Chips Alliance competence map (CNSC research) · IPCEI = IPCEI ME / ME-CT participant with a Bavarian site; details on the card'},
 de:{h:'Wertschöpfungskette',sub:'Alle Organisationen in einem Bild, geordnet nach der CNSC-Taxonomie: Spalten sind Stufen der Kette, Kästen die Segmente, Chips die einzelnen Unternehmen und Institute. Klick auf einen Chip öffnet die Organisationskarte. Der Punkt zeigt die Aktualität der letzten öffentlichen Aktivität (dunkel: diese Woche, mittel: diesen Monat, hell: älter oder noch nicht erfasst).',legend:['diese Woche','diesen Monat','älter oder noch nicht erfasst'],flow:'Fluss der Wertschöpfungskette',ipc:'? = Organisation noch ohne Unternehmensprofil (nur Wirtschaftsdaten) · gestrichelter Rahmen = nicht im Kompetenzatlas der Bavarian Chips Alliance (CNSC-Recherche) · IPCEI = Beteiligung an IPCEI ME / ME-KT mit bayerischem Standort; Details auf der Karte'}};
const MAPG=[
 {id:'design',codes:['1.1','1.2','1.3','1.4'],t:{cs:'1 Návrh a software',en:'1 Design & software',de:'1 Design & Software'}},
 {id:'equip',codes:['2.1','2.2','2.3'],t:{cs:'2 Zařízení a metrologie',en:'2 Equipment & metrology',de:'2 Anlagen & Messtechnik'}},
 {id:'subsys',codes:['2.4.1','2.4.2','2.4.3','2.4.4','2.4.5','2.4.6','2.5','F'],t:{cs:'2.4 Subsystémy, služby, infrastruktura',en:'2.4 Subsystems, services & fab infrastructure',de:'2.4 Subsysteme, Dienstleistungen, Fab-Infrastruktur'}},
 {id:'materials',codes:['3.1','3.2'],t:{cs:'3 Materiály',en:'3 Materials',de:'3 Materialien'}},
 {id:'fab',codes:['4.2','4.3','4.4','4.5','4.6'],t:{cs:'4 Výroba čipů',en:'4 Chip manufacturing',de:'4 Chipfertigung'}},
 {id:'pack',codes:['5.1','5.2','5.3'],t:{cs:'5 Pouzdření a test',en:'5 Packaging & test',de:'5 Packaging & Test'}},
 {id:'apps',codes:['6.1','6.2','6.3','6.4','6.5','6.6','D'],t:{cs:'6 Aplikace a distribuce',en:'6 Applications & distribution',de:'6 Anwendungen & Distribution'}},
 {id:'eco',codes:['7.1','7.2','7.3'],wide:true,t:{cs:'7 Výzkum, vzdělávání, politika a klastry',en:'7 Research, skills, policy & clusters',de:'7 Forschung, Bildung, Politik & Cluster'}}];
let MAPSEL=null;
function segName(m){ return String(L({cs:m.cs,en:m.en,de:m.de})).replace(/^[^ ]+ /,'').split('. ')[0].replace(/\.$/,''); }
function goMember(id){ showTab('members'); const el=document.getElementById('member-'+id); if(!el) return; el.scrollIntoView({behavior:'smooth',block:'center'}); document.querySelectorAll('.card.hl').forEach(c=>c.classList.remove('hl')); el.classList.add('hl'); setTimeout(()=>el.classList.remove('hl'),4000); }
// deep link #member-<id> (from the hub map or a shared link): open the card once search, language and the first render have settled, and again on every hash change
(function(){ function go(){ const h=(location.hash||'').slice(1); if(!h.startsWith('member-')) return; setTimeout(()=>goMember(decodeURIComponent(h.slice(7))), 400); } window.addEventListener('load', go); window.addEventListener('hashchange', go); })();
function renderMap(){
  const t=MAPT[LANG]||MAPT.en; $('mapH').textContent=t.h; $('mapSub').textContent=t.sub;
  const byCode={}; D.members.forEach(m=>{(byCode[m.code]=byCode[m.code]||[]).push(m)});
  Object.values(byCode).forEach(a=>a.sort((x,y)=>{const rx=ringOf(x.id),ry=ringOf(y.id); return rx!==ry?rx-ry:x.short.localeCompare(y.short)}));
  const used=new Set(MAPG.flatMap(g=>g.codes));
  const rest=Object.keys(byCode).filter(c=>!used.has(c)); if(rest.length) MAPG[MAPG.length-1].codes.push(...rest.filter(c=>!MAPG[MAPG.length-1].codes.includes(c)));
  const chip=m=>`<button class="vc-chip r${ringOf(m.id)}${(m.ipcei||[]).some(x=>x.by!==false)?' ipc':''}${m.ssm===false?' nonmem':''}" data-go="${esc(m.id)}" title="${esc(m.n)} · ${esc(m.city)}${m.verified?'':' · ?'}${(m.ipcei||[]).length?' · IPCEI '+m.ipcei.map(x=>x.p+' '+x.y).join(', '):''}" style="--c:var(--seg-${esc(m.s)})"><span class="d"></span>${esc(m.short)}${m.verified?'':'<span class="unvm" title="ohne Profil / no profile yet">?</span>'}${(m.ipcei||[]).some(x=>x.by!==false)?' <span class="ipcm">IPCEI</span>':''}</button>`;
  const cnt=g=>g.codes.reduce((a,c)=>a+((byCode[c]||[]).length),0);
  $('vcstages').innerHTML=`<button type="button" class="vc-stbtn${MAPSEL?'':' on'}" data-st="">${esc(({cs:'Vše',en:'All',de:'Alle'})[LANG]||'All')}<span class="n">${D.members.length}</span></button>`+MAPG.map(g=>`<button type="button" class="vc-stbtn${MAPSEL===g.id?' on':''}" data-st="${g.id}">${esc(L(g.t))}<span class="n">${cnt(g)}</span></button>`).join('');
  $('vcstages').querySelectorAll('.vc-stbtn').forEach(bt=>bt.onclick=()=>{const v=bt.dataset.st||null; MAPSEL=(MAPSEL===v)?null:v; renderMap();});
  $('vcmap').innerHTML=MAPG.filter(g=>!MAPSEL||g.id===MAPSEL).map(g=>{const segs=g.codes.filter(c=>byCode[c]); const n=segs.reduce((a,c)=>a+byCode[c].length,0); if(!n) return '';
    return `<div class="vc-stage${g.wide?' wide':''}"><h3>${esc(L(g.t))}</h3><div class="vc-n">${n}</div>`+segs.map(c=>`<div class="vc-seg"><h4><span><code>${esc(c)}</code>${esc(segName(byCode[c][0]))}</span><span>${byCode[c].length}</span></h4><div class="vc-chips">${byCode[c].map(chip).join('')}</div></div>`).join('')+`</div>`;}).join('');
  $('vclegend').innerHTML=[1,2,4].map((r,i)=>`<span><span class="vc-chip r${r}" style="pointer-events:none;padding:2px 6px"><span class="d"></span>${esc(t.legend[i])}</span></span>`).join('')+`<span>${esc(t.ipc)}</span>`;
  $('vcmap').querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>goMember(b.dataset.go));
}
"""
T=T.replace("function renderAll() {",MAP_JS+"function renderAll() {",1)
T=T.replace("function renderAll() { renderStatic(); renderStats(); renderRadar(); renderTop(); renderNews(); renderMembers(); renderCentres(); renderEvents(); renderAbout(); }","function renderAll() { renderStatic(); renderStats(); renderRadar(); renderTop(); renderNews(); renderMembers(); renderCentres(); renderEvents(); renderAbout(); renderMap(); }",1)

# ---- Bavarian Chips Alliance membership chip + CSS (appended patch)
BCA_JS=r"""const BCAT={cs:{partner:'Partner BCA',listed:'v atlasu BCA',operator:'Träger BCA',none:'mimo atlas BCA · rešerše CNSC',tip:{partner:'ve veřejném Kompetenzatlasu Bavarian Chips Alliance označeno jako Partner (Stand 16. 11. 2026)',listed:'uvedeno ve veřejném Kompetenzatlasu Bavarian Chips Alliance, bez označení Partner (Stand 16. 11. 2026)',operator:'Bayern Innovativ – provozovatel Kompetenzatlasu Bavarian Chips Alliance',none:'organizace není ve veřejném Kompetenzatlasu Bavarian Chips Alliance (Stand 16. 11. 2026); zařazena z rešerše CNSC'},via:'přes'},
 en:{partner:'BCA partner',listed:'in BCA atlas',operator:'BCA host',none:'not in BCA atlas · CNSC research',tip:{partner:'tagged as Partner in the public Bavarian Chips Alliance competence map (as of 16 Nov 2026)',listed:'listed in the public Bavarian Chips Alliance competence map without the Partner tag (as of 16 Nov 2026)',operator:'Bayern Innovativ – host of the Bavarian Chips Alliance competence map',none:'organisation not in the public Bavarian Chips Alliance competence map (as of 16 Nov 2026); added from CNSC research'},via:'via'},
 de:{partner:'Partner der BCA',listed:'im BCA-Atlas',operator:'Träger der BCA',none:'nicht im BCA-Atlas · CNSC-Recherche',tip:{partner:'im öffentlichen Kompetenzatlas der Bavarian Chips Alliance als Partner gekennzeichnet (Stand 16. 11. 2026)',listed:'im öffentlichen Kompetenzatlas der Bavarian Chips Alliance gelistet, ohne Partner-Kennzeichnung (Stand 16. 11. 2026)',operator:'Bayern Innovativ – Träger des Kompetenzatlas der Bavarian Chips Alliance',none:'Organisation nicht im öffentlichen Kompetenzatlas der Bavarian Chips Alliance (Stand 16. 11. 2026); aus CNSC-Recherche aufgenommen'},via:'über'}};
function bcaChip(m){const t=BCAT[LANG]||BCAT.de;const c=m.bca||'none';const via=(m.bcaAs&&m.bcaAs!==m.n&&c!=='none')?` (${t.via} ${m.bcaAs})`:'';return `<span class="chip ${c==='none'?'nonmem':'mem bca-'+c}" title="${esc(t.tip[c]+via)}">${esc(t[c])}</span>`;}
"""
T=T.replace("function renderAll() {",BCA_JS+"function renderAll() {",1)
T=T.replace("</style>",".chip.bca-partner{color:var(--text);border:1px solid var(--accent,#2563eb);background:transparent}.chip.bca-listed{color:var(--muted);border:1px solid var(--muted);background:transparent}.chip.bca-operator{color:var(--text);border:1px solid var(--accent,#2563eb);background:var(--accent-bg,rgba(37,99,235,.08))}\n</style>",1)
assert 'bcaChip(m)' in T and 'function bcaChip' in T
# ---- research note per language (CZ original, DE/EN translations)
OLD_NOTE="(m.note ? `<div class=\"note\">${esc(m.note)}</div>` : '')"
assert T.count(OLD_NOTE)==1
T=T.replace(OLD_NOTE,"(m.note ? `<div class=\"note\">${esc(L({cs:m.note,en:m.noteEn||m.note,de:m.noteDe||m.note}))}</div>` : '')",1)
# ---- organisation name per language (Czech research parentheticals translated)
OLD_RA="function renderAll() { renderStatic();"
assert T.count(OLD_RA)==1, T.count(OLD_RA)
T=T.replace(OLD_RA,"function renderAll() { D.members.forEach(m=>{ if(m.nn) m.n=m.nn[LANG]||m.nn.de||m.n; }); renderStatic();",1)
# ---- overview layout: full-width radar, legend below it (full width), then Top news; the "this week / this month" column is dropped
OLD_WRAP="""    <div class="radarwrap">
      <div class="radar"><div id="radarSvg"></div><div class="tip" id="tip"></div></div>
      <div>
        <div class="key" id="key"></div>
        <div class="seglist" id="seglist"></div>
      </div>
    </div>"""
assert T.count(OLD_WRAP)==1
T=T.replace(OLD_WRAP,"""    <div class="radarwrap full">
      <div class="radar"><div id="radarSvg"></div><div class="tip" id="tip"></div></div>
    </div>
    <div class="key keyfull" id="key"></div><div class="seglist" id="seglist" hidden></div>""",1)
OLD_KEYHTML="""  $('key').innerHTML = levels + `<div class="rk legend" style="--c:var(--line)"><div class="n">${esc(t.legendH)}</div>` +
    t.legend.map(([k, v]) => `<div class="li"><b>${esc(k)}</b> ${esc(v)}</div>`).join('') +
    `<div class="li"><b>${esc(t.legendQuiet)}</b> ${quietN} ${esc(t.legendQuiet2)}</div><div class="seglist">${seglist}</div></div>`;"""
assert T.count(OLD_KEYHTML)==1
T=T.replace(OLD_KEYHTML,"""  $('key').innerHTML = `<div class="rk legend" style="--c:var(--line)"><div class="n">${esc(t.legendH)}</div><div class="lis">` +
    t.legend.map(([k, v]) => `<div class="li"><b>${esc(k)}</b> ${esc(v)}</div>`).join('') +
    `<div class="li"><b>${esc(t.legendQuiet)}</b> ${quietN} ${esc(t.legendQuiet2)}</div></div><div class="seglist">${seglist}</div></div>`;""",1)
T=T.replace("</style>",".radarwrap.full{display:block}.key.keyfull{margin:12px 0 26px}.key.keyfull .rk.legend{padding:10px 16px 12px}.key.keyfull .rk.legend .lis{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:2px 22px}.key.keyfull .rk.legend .seglist{display:flex;flex-wrap:wrap;gap:4px 16px}\n</style>",1)
# bigger drawing area so that every active organisation gets a label
OLD_GEO="const W = 1180, H = 770, C = W / 2, CY = 385, R = [0, 210, 342];"
assert T.count(OLD_GEO)==1
T=T.replace(OLD_GEO,"const W = 1500, H = 1010, C = W / 2, CY = 500, R = [0, 282, 458];",1)
OLD_MAXL="const MAXL = 56;"
assert T.count(OLD_MAXL)==1
T=T.replace(OLD_MAXL,"const MAXL = Infinity;",1)
# ---- time-zone readout: the mouse position over the radar is translated into "ring / week back / days ago" in the top-left corner
OLD_TIP="  const tip = $('tip'), box = $('radarSvg');"
assert T.count(OLD_TIP)==1
ZONE_JS=r"""  const tip = $('tip'), box = $('radarSvg');
  (() => {
    const svgEl = box.querySelector('svg'); if (!svgEl) return;
    const zone = document.createElementNS('http://www.w3.org/2000/svg', 'text');
    zone.setAttribute('x', 12); zone.setAttribute('y', 26); zone.setAttribute('font-size', 15); zone.setAttribute('font-weight', 600); zone.setAttribute('fill', '#c9d1dc'); zone.setAttribute('font-family', 'Inter,sans-serif'); zone.setAttribute('pointer-events', 'none');
    svgEl.appendChild(zone);
    const upd = new Date(D.meta.updated + 'T12:00:00');
    const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    const fd = dt => LANG === 'en' ? `${dt.getDate()} ${MON[dt.getMonth()]}` : `${dt.getDate()}. ${dt.getMonth() + 1}.`;
    const ago = n => { const x = new Date(upd); x.setDate(x.getDate() - n); return x; };
    const ZT = {cs:{r1:'Prstenec 1 · posledních 7 dní', r2:(w,d)=>`Prstenec 2 · ${w}. týden zpět · ≈ před ${d} dny`, out:'mimo prstence · bez aktivity za posledních 31 dní'},
                en:{r1:'Ring 1 · last 7 days', r2:(w,d)=>`Ring 2 · week ${w} back · ≈ ${d} days ago`, out:'outside the rings · no activity in the last 31 days'},
                de:{r1:'Ring 1 · letzte 7 Tage', r2:(w,d)=>`Ring 2 · Woche ${w} zurück · ≈ vor ${d} Tagen`, out:'außerhalb der Ringe · keine Aktivität in den letzten 31 Tagen'}};
    const zt = ZT[LANG] || ZT.de;
    svgEl.addEventListener('mousemove', e => {
      const pt = svgEl.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      const ctm = svgEl.getScreenCTM(); if (!ctm) return;
      const q = pt.matrixTransform(ctm.inverse());
      const r = Math.hypot(q.x - C, q.y - CY);
      let s;
      if (r <= R[1]) s = `${zt.r1} (${fd(ago(6))} – ${fd(upd)})`;
      else if (r <= R[2]) { const day = Math.round(8 + (r - R[1]) / (R[2] - R[1]) * 23); const w = Math.min(5, Math.ceil(day / 7)); s = `${zt.r2(w, day)} (${fd(ago(w * 7 - 1))} – ${fd(ago((w - 1) * 7))})`; }
      else s = zt.out;
      zone.textContent = s;
    });
    svgEl.addEventListener('mouseleave', () => { zone.textContent = ''; });
  })();"""
T=T.replace(OLD_TIP,ZONE_JS,1)
# --- geographic map block at the top of the Overview (organisations per city, Chips Act layers, critical nodes) ---
OLD_STATS='    <div class="stats" id="stats"></div>'
assert T.count(OLD_STATS)==1
OLD_LEDE='  <p class="lede" id="lede"></p>'
assert T.count(OLD_LEDE)==1
T=T.replace(OLD_LEDE, GEO_HTML+OLD_LEDE,1)   # map first, right under the page title (same as the country radars)
T=T.replace("</style>",GEO_CSS+"</style>",1)
import v2_blocks
T=T.replace("function renderAll() {",v2_blocks.regionalize(GEO_JS)+"function renderAll() {",1)   # "in the country" -> "in the region"
assert T.count("renderAbout(); renderMap(); }")==1
T=T.replace("renderAbout(); renderMap(); }","renderAbout(); renderMap(); renderGeo(); }",1)
assert T.count(OLD_RUN)==1
T=T.replace(OLD_RUN,"""    document.querySelectorAll('#geoSvg g.cty').forEach(g => { if (!words.length){ g.classList.remove('qdim'); return; } const c = (typeof GCL !== 'undefined' && GCL[+g.dataset.i]) || {ids: []}; const hit = c.ids.some(id => { const m = memById[id]; const n = m && last[m.id]; const txt = norm(m ? [m.n, m.short, m.city, m.code, m.cs, m.en, m.de, n && n.cs, n && n.en, n && n.de].filter(Boolean).join(' ') : ''); return words.every(w => txt.includes(w)); }); g.classList.toggle('qdim', !hit); });
"""+OLD_RUN,1)
assert 'renderGeo(); }' in T and 'id="geo"' in T
assert 'renderMap();' in T and 'id="p-map"' in T and "'map','news'" in T
# ---- v2 blocks shared with the country radars (tools/v2_blocks.py): Chips Act footprint, changes, capacities, programmes, gap, what-if, validation, chips, 'i' toggles, embed/brief boxes ----
import v2_blocks
T=v2_blocks.inject(T, (d.get('gap') or {}).get('ccn') or {}, 'https://smarterinstruments.github.io/Bavaria-Radar/map.html', regional=True, chip_anchor='${bcaChip(m)}')
html=T.replace('/*__DATA__*/',body)
open('index.html','w',encoding='utf-8').write(html)
print(len(html),'companies',len(d['members']),'news',len(d['news']),'events',len(d['events']))
