#!/usr/bin/env python3
"""发布后把 public/ 文章索引进 D1 blog-search 库（供 /api/search）。
用法: python3 blog_d1_sync.py  (需环境变量 CF_TOKEN，或 /root/hermes-secrets/cf_token.txt)
"""
import os, re, json, html, urllib.request, sys

DBID = '5a99e918-7e0e-43e6-b4e6-dc578508af55'
ACCT = 'a40cd80594781f27b0728504738b1219'

def token():
    if os.environ.get('CF_TOKEN'): return os.environ['CF_TOKEN']
    return open('/root/hermes-secrets/cf_token.txt').read().strip()

def q(sql, params=None):
    req = urllib.request.Request(
        f'https://api.cloudflare.com/client/v4/accounts/{ACCT}/d1/database/{DBID}/query',
        data=json.dumps({'sql': sql, 'params': params or []}).encode(),
        headers={'Authorization': 'Bearer ' + token(), 'User-Agent': 'Mozilla/5.0',
                 'Content-Type': 'application/json'})
    try:
        body = urllib.request.urlopen(req, timeout=120).read()
        return json.loads(body) if body else {'success': True}
    except urllib.error.HTTPError as e:
        return {'success': False, 'err': e.read().decode()[:200]}

def build_rows(root='public'):
    rows = []
    for dirpath, dirs, files in os.walk(root):
        if dirpath.count(os.sep) > 3: continue  # 只要 分类/文章/index.html 两层
        if 'index.html' not in files: continue
        try: doc = open(os.path.join(dirpath, 'index.html'), encoding='utf-8').read()
        except Exception: continue
        m = re.search(r'<title>(.*?)</title>', doc, re.S)
        title = html.unescape(m.group(1)).strip() if m else ''
        title = re.sub(r'\s*\|\s*AndruBlog\s*$', '', title)
        if not title or title == 'AndruBlog': continue
        body = re.sub(r'<script.*?</script>|<style.*?</style>', '', doc, flags=re.S)
        body = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', body))).strip()
        rel = os.path.relpath(dirpath, root).replace(os.sep, '/')
        rows.append({'url': '/' + rel + '/', 'title': title, 'excerpt': body[:200]})
    seen = set(); uniq = []
    for r in rows:
        if r['url'] in seen: continue
        seen.add(r['url']); uniq.append(r)
    return uniq

def main():
    rows = build_rows()
    print('索引行数', len(rows))
    ok = 0; fail = 0
    for i in range(0, len(rows), 20):
        chunk = rows[i:i+20]
        sql = ('INSERT INTO posts (url,title,excerpt,category) VALUES '
               + ','.join(['(?,?,?,?)'] * len(chunk))
               + ' ON CONFLICT(url) DO UPDATE SET title=excluded.title, excerpt=excluded.excerpt, category=excluded.category;')
        params = []
        for r in chunk:
            cat = r['url'].strip('/').split('/')[0] if '/' in r['url'].strip('/') else ''
            params += [r['url'], r['title'], r['excerpt'], cat]
        rr = q(sql, params)
        if rr.get('success'): ok += len(chunk)
        else:
            fail += 1
            if fail == 1: print('首错:', json.dumps(rr, ensure_ascii=False)[:250])
    print('写入 ok=%d 失败批=%d' % (ok, fail))
    total = q('SELECT COUNT(*) c FROM posts')['result'][0]['results']
    print('库内总数:', total)
    sys.exit(0 if fail == 0 else 1)

if __name__ == '__main__':
    main()
