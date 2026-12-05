import json, urllib.request, urllib.parse, time

UA = {'User-Agent': 'NCKH-Audit/1.0 (mailto:research@example.org)'}


def q(title, rows=8, attempt=6):
    url = ('https://api.crossref.org/works?rows=%d&select=DOI,title,container-title,issued,author'
           '&query.title=%s' % (rows, urllib.parse.quote(title)))
    req = urllib.request.Request(url, headers=UA)
    for i in range(attempt):
        try:
            with urllib.request.urlopen(req, timeout=30) as f:
                return json.load(f)['message']['items']
        except Exception as e:
            code = getattr(e, 'code', None)
            if code == 429:
                wait = 8 * (i + 1)
                print('  [429] waiting %ds (attempt %d/%d)' % (wait, i + 1, attempt))
                time.sleep(wait)
                continue
            print('  ERR', e)
            return []
    return []


QUERIES = [
    ('KAHN_SWARTZ_1998', 'Pitfalls of bibliometric measurement in software engineering'),
    ('BOOTH_2012', 'Making literature reviews work a software engineering perspective'),
    ('BOOTH_2022', 'Making Literature Reviews Work An Evolutionary Software Engineering Perspective'),
]

for label, title in QUERIES:
    print('=' * 72)
    print(label)
    items = q(title)
    if not items:
        print('  (no results)')
    for it in items:
        doi = it.get('DOI', '')
        t = (it.get('title') or [''])[0]
        ct = (it.get('container-title') or [''])[0]
        y = it.get('issued', {}).get('date-parts', [[None]])[0][0]
        au = ', '.join(a.get('family', '') for a in (it.get('author') or [])[:5])
        print('  DOI : ' + doi)
        print('  TTL : ' + t[:110])
        print('  VEN : ' + ct[:85] + ' | ' + str(y) + ' | ' + au)
    time.sleep(4)
