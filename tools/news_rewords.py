#!/usr/bin/env python3
"""Replace person names by functions in news, event and organisation-card texts (tools/data/news_rewords.json); items are kept. apply(news) edits in place and returns the list;
check(news, label) raises if a listed name is still present."""
import json, pathlib
_H = pathlib.Path(__file__).resolve().parent
_F = next(f for f in (_H / 'data' / 'news_rewords.json', _H.parent / 'data' / 'news_rewords.json') if f.exists())
RW = json.load(open(_F, encoding='utf-8'))
KEYS = ('cs', 'en', 'de', 'note', 'noteEn', 'noteDe')
def apply(news, keys=KEYS):
    for n in news:
        for L in keys:
            t = n.get(L)
            if not t: continue
            for old, new in RW['subs']:
                if old in t: t = t.replace(old, new)
            n[L] = t
    return news
def check(news, label='', keys=KEYS):
    bad = [(i, nm) for i, n in enumerate(news) for nm in RW['names'] if any(nm in (n.get(L) or '') for L in keys)]
    if bad: raise SystemExit(f'person names left in news texts {label}: {bad[:10]}')
    return True
