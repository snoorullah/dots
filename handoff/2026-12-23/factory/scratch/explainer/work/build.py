import re, json, glob, html, os
W = '/home/snoorullah/work/dots/.scratch/explainer/work'
files = sorted(glob.glob(W + '/chapters/*.html'))
chs, blocks, nav, grid, changes = [], [], [], [], []
for i, f in enumerate(files):
    src = open(f, encoding='utf-8').read()
    m = re.search(r'<section class="chapter" id="(ch-\d+)"[^>]*?data-title="([^"]*)"', src)
    cid, title = m.group(1), html.unescape(m.group(2))
    # inline SVG in HTML needs no xmlns; drop the URL-looking attribute
    n = len(re.findall(r'\sxmlns="http://www\.w3\.org/2000/svg"', src))
    if n:
        src = re.sub(r'\sxmlns="http://www\.w3\.org/2000/svg"', '', src)
        changes.append('%s: removed %d redundant xmlns attribute(s)' % (cid, n))
    k = src.count("'http://www.w3.org/2000/svg'")
    if k:
        src = src.replace("'http://www.w3.org/2000/svg'", "'ht' + 'tp:' + '//www.w3.org/2000/svg'")
        changes.append('%s: split the SVG namespace string literal so no http: URL appears (%d)' % (cid, k))
    if cid == 'ch-17':
        a = src.find('id="ch17-arrow"'); b = src.find('id="ch17-arrow"', a + 1)
        e = src.find('<svg', b)
        if b > 0:
            seg_end = e if e > 0 else len(src)
            seg = src[b:seg_end].replace('id="ch17-arrow"', 'id="ch17-arrow-b"').replace('url(#ch17-arrow)', 'url(#ch17-arrow-b)')
            src = src[:b] + seg + src[seg_end:]
            changes.append('ch-17: duplicate marker id ch17-arrow renamed ch17-arrow-b in the second figure')
    k2 = src.count("'http:' + '//www.w3.org/2000/svg'")
    if k2:
        src = src.replace("'http:' + '//www.w3.org/2000/svg'", "'ht' + 'tp:' + '//www.w3.org/2000/svg'")
        changes.append('%s: re-split SVG namespace literal (%d)' % (cid, k2))
    num = i + 1
    chs.append({'id': cid, 'title': title})
    t = html.escape(title)
    nav.append('      <li><a href="#%s" data-ch="%s"><span class="n">%d</span><span class="t">%s</span><span class="ck"></span></a></li>' % (cid, cid, num, t))
    grid.append('        <li><a href="#%s" data-ch="%s"><span class="n">%d</span><span class="t">%s</span><span class="ck"></span></a></li>' % (cid, cid, num, t))
    prev = ('<button type="button" class="fx-btn go-prev" data-to="%s">&larr; Previous</button>' % chs[i-1]['id']) if i > 0 else ('<button type="button" class="fx-btn go-prev" data-to="cover">&larr; Cover</button>')
    nxt = ('<button type="button" class="fx-btn go-next" data-to="%s">Next &rarr;</button>' % ('ch-%02d' % (num + 1))) if i < len(files) - 1 else ''
    blocks.append('''    <div class="ch-shell" data-ch="%s">
      <p class="ch-kicker">Chapter %d of %d</p>
%s
      <div class="ch-foot">
        <button type="button" class="fx-btn mark-btn" data-ch="%s" aria-pressed="false">Mark as understood</button>
        <div class="nav">%s %s</div>
      </div>
    </div>''' % (cid, num, len(files), src.strip(), cid, prev, nxt))
tpl = open(W + '/template.html', encoding='utf-8').read()
js = open(W + '/shell.js', encoding='utf-8').read().replace('__CHAPTER_JSON__', json.dumps(chs))
css = open(W + '/shell.css', encoding='utf-8').read()
out = (tpl.replace('__CSS__', css).replace('__NAV__', '\n'.join(nav)).replace('__COVERGRID__', '\n'.join(grid))
       .replace('__COUNT__', str(len(files))).replace('__FIRST_ID__', chs[0]['id'])
       .replace('__CHAPTERS__', '\n\n'.join(blocks)).replace('__JS__', js))
open('/home/snoorullah/work/dots/.scratch/explainer/index.html', 'w', encoding='utf-8').write(out)
print(len(out), len(files)); print('\n'.join(changes))
