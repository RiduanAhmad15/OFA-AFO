import json, hashlib, random, os
study = open('study.js', encoding='utf-8').read().rstrip('\n')
cats, rows, counts, seen = [], [], {'lead': 0, 'ciso': 0}, set()
for fname, bank in [('lead1', 'lead'), ('lead2', 'lead'), ('ciso1', 'ciso'), ('ciso2', 'ciso')]:
    cat = None
    for ln in open(f'data/{fname}.txt', encoding='utf-8'):
        ln = ln.strip()
        if not ln:
            continue
        if ln.startswith('# '):
            cat = ln[2:].strip()
            if cat not in cats:
                cats.append(cat)
            continue
        q, right, w1, w2, w3, expl = [p.strip() for p in ln.split(' || ')]
        assert q not in seen
        seen.add(q)
        qid = ('L' if bank == 'lead' else 'C') + hashlib.sha1(q.encode()).hexdigest()[:8]
        opts = [right, w1, w2, w3]
        order = [0, 1, 2, 3]
        random.Random(qid).shuffle(order)
        rows.append([qid, bank, cats.index(cat), q, [opts[i] for i in order], order.index(0), expl])
        counts[bank] += 1
html = open('template.html', encoding='utf-8').read()
html = (html.replace('__STUDY__', study).replace('__CATS__', json.dumps(cats, ensure_ascii=False))
        .replace('__MCQ__', json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
        .replace('__NLEAD__', str(counts['lead'])).replace('__NCISO__', str(counts['ciso'])))
os.makedirs('_site', exist_ok=True)
open('_site/index.html', 'w', encoding='utf-8').write(html)
print(counts)
