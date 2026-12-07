#!/usr/bin/env python3
"""KV 增量同步：只上传内容有变化的文件，大幅节省每日写入额度。
用法：python3 kv_sync.py [--force]   （--force 全量重传）
"""
import os, json, hashlib, urllib.request, urllib.parse, time, sys

TOK = open('/tmp/cf_token.txt').read().strip()
NS = '55bee065ccad4dda8c1e42f159cfbab7'; ACCT = 'a40cd80594781f27b0728504738b1219'
MIME = {'.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8',
        '.js': 'application/javascript; charset=utf-8', '.json': 'application/json',
        '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif',
        '.svg': 'image/svg+xml', '.xml': 'application/xml', '.webp': 'image/webp',
        '.ico': 'image/x-icon', '.woff': 'font/woff', '.woff2': 'font/woff2',
        '.ttf': 'font/ttf', '.otf': 'font/otf', '.txt': 'text/plain'}
MANIFEST = os.path.join(os.path.dirname(__file__), '.kv_manifest.json')

def kv_put(key, data, ct):
    for i in range(3):
        try:
            req = urllib.request.Request(
                f'https://api.cloudflare.com/client/v4/accounts/{ACCT}/storage/kv/namespaces/{NS}/values/{key}',
                data=data, method='PUT',
                headers={'Authorization': f'Bearer {TOK}', 'User-Agent': 'Mozilla/5.0', 'Content-Type': ct})
            return json.loads(urllib.request.urlopen(req, timeout=120).read())['success']
        except Exception:
            time.sleep(3)
    return False

def kv_delete(key):
    req = urllib.request.Request(
        f'https://api.cloudflare.com/client/v4/accounts/{ACCT}/storage/kv/namespaces/{NS}/values/{key}',
        method='DELETE', headers={'Authorization': f'Bearer {TOK}', 'User-Agent': 'Mozilla/5.0'})
    try: urllib.request.urlopen(req, timeout=60); return True
    except Exception: return False

def main():
    force = '--force' in sys.argv
    root = os.path.join(os.path.dirname(__file__), 'public')
    old = {}
    if os.path.exists(MANIFEST) and not force:
        old = json.load(open(MANIFEST))
    new_manifest = dict(old)  # 成功即记账的清单
    new, uploaded, deleted, failed = {}, 0, 0, 0
    # 收集全部文件并排序：索引页/导航页优先（额度紧张时保证统计与导航先正确）
    flist = []
    for dp, _, fns in os.walk(root):
        for fn in fns:
            flist.append(os.path.join(dp, fn))
    def _pri(p):
        rel = os.path.relpath(p, root)
        if rel == 'index.html': return 0
        if rel.endswith('index.html') and rel.count('/') <= 2: return 1  # 分类/归档/标签页
        if rel.endswith(('sitemap.xml', 'search.xml', 'css/main.css')): return 2
        return 3  # 文章页与图片
    flist.sort(key=_pri)
    for p in flist:
        fn = os.path.basename(p)
        rel = os.path.relpath(p, root).replace(os.sep, '/')
        key = 'blog/' + urllib.parse.quote(rel)
        data = open(p, 'rb').read()
        md5 = hashlib.md5(data).hexdigest()
        new[rel] = md5
        if old.get(rel) == md5:
            continue  # 未变化，跳过（省写入）
        ct = MIME.get(os.path.splitext(fn)[1].lower(), 'application/octet-stream')
        if kv_put(key, data, ct):
            uploaded += 1; print('UP', rel)
            new_manifest[rel] = md5  # 成功即记账，避免下次重复上传
        else:
            failed += 1; print('FAIL', rel)
    # 删除远端已不存在的文件（也消耗写入额度，同样只删真消失的）
    for rel in list(old.keys()):
        if rel not in new:
            key = 'blog/' + urllib.parse.quote(rel)
            if kv_delete(key): deleted += 1; print('DEL', rel)
    # 无论有无失败都写清单：失败的下次只补失败的（省每日写入额度）
    json.dump(new_manifest, open(MANIFEST, 'w'))
    print(f'完成：上传 {uploaded}，删除 {deleted}，跳过 {len(new) - uploaded}，失败 {failed}')

if __name__ == '__main__':
    main()
