import json, os, re, sys, html
ROOT = '/home/claude/ripstix/public_html/column'
sys.path.insert(0, os.path.dirname(__file__))
from a1 import A1
from a2 import A2
ARTICLES = A1 + A2
NEW = {a['slug']: a for a in ARTICLES}
def rel_info(slug):
    if slug in NEW: return NEW[slug]['cat'], NEW[slug]['title']
    h = open(f'{ROOT}/{slug}/index.php').read()
    cat = re.search(r'<p class="cat">([^<]*)', h).group(1); t = re.search(r'<h1>([^<]*)', h).group(1)
    return cat, t
def esc(s): return html.escape(s, quote=True)
def ld(a):
    U = '<?=$U?>'
    data = [
        {"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'],
         "datePublished": a['date'], "dateModified": a['date'],
         "author": {"@type": "Organization", "name": "RIPSTIX / SPLASH（株式会社LTR）"},
         "publisher": {"@type": "Organization", "name": "RIPSTIX / SPLASH", "logo": {"@type": "ImageObject", "url": U + "apple-touch-icon.png"}},
         "image": U + "ogp.jpg", "mainEntityOfPage": U + "column/" + a['slug'] + "/", "inLanguage": "ja"},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "トップ", "item": U},
            {"@type": "ListItem", "position": 2, "name": "コラム", "item": U + "column/"},
            {"@type": "ListItem", "position": 3, "name": a['crumb'], "item": U + "column/" + a['slug'] + "/"}]},
    ]
    data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', ans)}} for q, ans in a['faq']]})
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, indent=1) + '</script>'
def page(a):
    full = a['title'] + '｜RIPSTIX'
    head = f'''<?php require __DIR__ . '/../../private/seo.php'; rx_gate('{a['date']}'); $U = seo_base(); ?>
<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full)}</title>
<meta name="description" content="{esc(a['desc'])}">
<link rel="canonical" href="<?=$U?>column/{a['slug']}/">
<meta property="og:url" content="<?=$U?>column/{a['slug']}/">
<meta property="og:image" content="<?=$U?>ogp.jpg">
<meta property="og:type" content="article">
<meta property="og:site_name" content="RIPSTIX">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(a['desc'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d2230">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../../column/column.css">
{ld(a)}</head>
<body>
<header class="ch"><a class="logo" href="../../">RIPSTIX<small>BY SPLASH · SHIRASUKA</small></a><nav><a href="../../column/">コラム</a><a href="../../#repair">修理</a><a class="cta" href="../../#builder">ボードをつくる</a></nav></header>'''
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in a['toc'])
    d = a['date']
    main = (f'<main class="cw"><nav class="crumbs" aria-label="パンくずリスト"><a href="../../">トップ</a> › <a href="../../column/">コラム</a> › <span>{a["crumb"]}</span></nav>'
            f'<article><p class="cat">{a["cat"]}</p><h1>{a["title"]}</h1><p class="meta"><time datetime="{d}">{d.replace("-", ".")}</time>　文・RIPSTIX / SPLASH</p>'
            f'<p class="lead">{a["lead"]}</p><nav class="toc" aria-label="目次"><b>目次</b><ol>{toc}</ol></nav><div class="body">\n{a["body"].strip()}\n</div>')
    faq = '<section class="faq" id="faq"><h2>よくある質問</h2>' + ''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in a['faq']) + '</section></article>'
    cta = (f'<aside class="cta-box"><b>{a["cta"][0]}</b><p>{a["cta"][1]}</p><div><a class="btn" href="tel:0470474334">電話で予約する</a>'
           '<a class="btn ghost" href="https://www.instagram.com/ripstix.surfboard.splash/" target="_blank" rel="noopener">Instagram で相談</a>'
           '<a class="btn ghost" href="../../#access">アクセス・営業時間</a></div></aside>')
    rel = '<section class="rel"><h2>あわせて読みたい</h2><ul>' + ''.join(f'<li><a href="../../column/{s}/"><span>{c}</span>{t}</a></li>' for s, (c, t) in ((x, rel_info(x)) for x in a['related'])) + '</ul></section></main>'
    foot = ('<footer class="cf"><div><b>RIPSTIX / SPLASH</b><p>千葉県南房総市和田町白渚586-2（白渚ポイント目の前）<br>TEL 0470-47-4334　運営：株式会社LTR</p></div>'
            '<nav><a href="../../">トップ</a><a href="../../column/">コラム一覧</a><a href="../../#access">アクセス</a><a href="../../privacy.html">プライバシーポリシー</a>'
            '<a href="https://www.instagram.com/ripstix.surfboard.splash/" target="_blank" rel="noopener">Instagram</a></nav><small>© RIPSTIX / SPLASH</small></footer>\n</body>\n</html>\n')
    return head + main + faq + cta + rel + foot
GATED = {'minamiboso-surfing': '2026-11-25', 'original-surfboard': '2026-11-26', 'chiba-south-surfing': '2026-11-27',
 'ripstix-surfboard': '2026-12-01', 'splash-shirasuka': '2026-12-02', 'shaper-yoshida-masayuki': '2026-12-03', 'minamiboso-sightseeing': '2026-12-04', 'minamiboso-surf-trip': '2026-12-05', 'minamiboso-surf-experience': '2026-11-29'}
GATED.update({x['slug']: x['date'] for x in ARTICLES})
def gate_links(h, own_date):
    def li_whole(m):
        d = GATED.get(m.group(1))
        if not d or d <= own_date: return m.group(0)
        return f"<?php if (rx_live('{d}')): ?>{m.group(0).replace('<a href', '<a data-g=1 href')}<?php endif; ?>"
    def a_tag(m):
        slug, inner = m.group(1), m.group(2); d = GATED.get(slug)
        if not d or d <= own_date: return m.group(0)
        return f"<?php if (rx_live('{d}')): ?>{m.group(0)}<?php else: ?>{re.sub(r'<span>[^<]*</span>', '', inner)}<?php endif; ?>"
    h = re.sub(r'<li><a href="\.\./\.\./column/([a-z0-9-]+)/"><span>.*?</a></li>', li_whole, h)
    h = re.sub(r'<a href="\.\./\.\./column/([a-z0-9-]+)/">(.*?)</a>', a_tag, h)
    return h.replace('<a data-g=1 href', '<a href')
for a in ARTICLES:
    os.makedirs(f"{ROOT}/{a['slug']}", exist_ok=True)
    open(f"{ROOT}/{a['slug']}/index.php", 'w').write(gate_links(page(a), a['date']))
    t = re.sub(r'<[^>]+>', '', a['lead'] + a['body'] + ''.join(q + x for q, x in a['faq']))
    links = re.findall(r'href="\.\./\.\./column/([^/"]+)/', a['body'])
    print(a['date'], a['slug'], 'title', len(a['title']), 'desc', len(a['desc']), 'chars', len(re.sub(r'\s', '', t)), 'missing', [l for l in links if not os.path.isdir(f'{ROOT}/{l}') and l not in GATED])
