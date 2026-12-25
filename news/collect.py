"""RSSから朝のニュースの見出しを集め、day.json に保存する。"""
import json, re, sys, time, urllib.request as U, xml.etree.ElementTree as X
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

JST = timezone(timedelta(hours=9))
now = datetime.now(JST)
YAHOO = 'https://news.yahoo.co.jp/rss/topics/%s.xml'
BBC = 'https://feeds.bbci.co.uk/news/%s/rss.xml'
JAPAN = 'top-picks domestic business local it science sports entertainment'.split()
WORLD = 'world business technology science_and_environment'.split()


def get(url):
    for n in range(3):
        try:
            req = U.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            root = X.fromstring(U.urlopen(req, timeout=15).read())
            break
        except Exception as e:
            print('FAILED', url, e, file=sys.stderr)
            time.sleep(2 * n)
    else:
        return []
    out = []
    for i in root.iter('item'):
        title, link = ((i.findtext(k) or '').strip() for k in ('title', 'link'))
        link = link.split('?')[0]
        try:
            t = parsedate_to_datetime(i.findtext('pubDate')).astimezone(JST)
        except Exception:
            continue
        if title and link.startswith('https://'):
            out.append((t, title, link))
    return out


def pick(feeds, source, hours, skip=()):
    seen, out = set(skip), []
    for t, title, link in (x for f in feeds for x in f):
        if now - t > timedelta(hours=hours) or link in seen or title in seen:
            continue
        if re.search('/(videos|iplayer|sounds)/', link):
            continue
        seen |= {title, link}
        out.append(dict(title=title, source=source, url=link,
                        time=f'{t.month}月{t.day}日 {t:%H:%M}'))
    return out[:30]


with ThreadPoolExecutor(6) as p:
    ja = list(p.map(get, [YAHOO % c for c in JAPAN + ['world']]))
    en = list(p.map(get, [BBC % c for c in WORLD]))
day = dict(date=f'{now:%Y-%m-%d}', updated=f'{now.hour}:{now:%M}',
           japan=pick(ja[:-1], 'Yahoo!ニュース', 36, {x[2] for x in ja[-1]}),
           world=pick(en, 'BBC News', 48))
print(day['date'], day['updated'], len(day['japan']), len(day['world']))
if min(len(day['japan']), len(day['world'])) < 10:
    sys.exit('件数が足りないため、前回のニュースを残します。')
Path(__file__).with_name('day.json').write_text(
    json.dumps(day, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
