"""Reference texts named by Article 2 of the Constitution of Turkmenistan: the two UN General Assembly
resolutions on the permanent neutrality of Turkmenistan (A/RES/50/80 A of 12 December 1995 and
A/RES/69/285 of 3 June 2015), English official text from the UN Official Document System.

    python tools/constitution/append.py OUTDIR [PDFDIR]

Downloads the PDFs (or reads res50-80.pdf / res69-285.pdf from PDFDIR), extracts text with `pdftotext -layout`
(poppler), drops page furniture (symbols, job numbers, page headers), and writes
OUTDIR/international/<name>/{README.md, preamble.md, paragraph-N.md, footnotes.md}. Only part A of resolution
50/80 is taken (part B onwards concerns other subjects). Every written paragraph is checked to occur in the
extracted source text (whitespace-normalised) and N/N match is printed. Commit with Kind: reference.

    python tools/constitution/append.py --notes OUTDIR [HTMLFILE]

Reads the Constitution page of the Mejlis (https://mejlis.gov.tm/single-law/107?lang=tm) and writes
OUTDIR/konstitusiya/notes.json: the official publication note of Constitutional Law No 448-V of 14 September 2016
that approved the revised Constitution, its entry-into-force article, the list of amending Constitutional Laws given
on the page, and every article the page marks as repealed ("... güýjüni ýitiren diýip ykrar edilen"). Each quoted
note is checked against the page text (N/N match). Commit with Kind: documentation.
"""
import os, re, subprocess, sys, urllib.request
from pathlib import Path

ODS = 'https://documents.un.org/api/symbol/access?s={}&l=en&t=pdf'
RES = [
    ('A/RES/50/80', 'res50-80', 'un-ga-resolution-50-80-a-permanent-neutrality',
     'United Nations General Assembly resolution 50/80 A: Permanent neutrality of Turkmenistan',
     '1995-12-12', '90th plenary meeting, 12 December 1995 (part A of resolution 50/80, "Maintenance of international security")',
     'Permanent neutrality of Turkmenistan', '90th plenary meeting'),
    ('A/RES/69/285', 'res69-285', 'un-ga-resolution-69-285-permanent-neutrality',
     'United Nations General Assembly resolution 69/285: Permanent neutrality of Turkmenistan',
     '2015-06-03', '92nd plenary meeting, 3 June 2015', '69/285. Permanent neutrality of Turkmenistan',
     '2/2'),
]
FURNITURE = re.compile(r'^(A/RES/\d+/\d+.*|Page \d+|/\.\.\.|\d{2}-\d{5}.*|\*\d+\*|\d/\d|_+|Please recycle)$')


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def text_of(pdf):
    return subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, check=True).stdout.decode('utf-8')


def split(raw, start, end):
    body = raw[raw.index(start) + len(start):]
    body = body[:body.index(end)]
    lines = []
    for line in body.splitlines():
        s = line.strip()
        if FURNITURE.match(s) or s.startswith('A/RES/69/285') or s.startswith('A/RES/50/80'):
            continue
        lines.append(s)
    paras, cur = [], []
    for s in lines:
        if not s:
            if cur:
                paras.append(' '.join(cur)); cur = []
            continue
        cur.append(s)
    if cur:
        paras.append(' '.join(cur))
    # footnote lines (e.g. "1 Resolution 46/182, annex.") are separated out
    fp = [p for p in paras if re.match(r'^\d \S', p) and len(p) < 200]
    paras = [p for p in paras if p not in fp]
    foot = [f for p in fp for f in re.split(r' (?=\d+ [A-Z])', p)]
    # pdftotext puts a blank line inside some paragraphs: join a line that does not end a sentence or clause
    merged = []
    for p in paras:
        if merged and not re.search(r'[,;:.]\d?$', merged[-1]) and not merged[-1].endswith('The General Assembly,'):
            merged[-1] += ' ' + p
        else:
            merged.append(p)
    merged = [re.sub(r' \d+(st|nd|rd|th) plenary meeting \d+ \w+ \d{4}$', '', m) for m in merged]
    merged = [m for m in merged if not re.fullmatch(r'\d+(st|nd|rd|th) plenary meeting( \d+ \w+ \d{4})?', m)]
    return merged, foot


def main():
    out = Path(sys.argv[1]); src = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    ok = tot = 0
    for sym, stem, folder, title, date, meeting, start, end in RES:
        if src and (src / (stem + '.pdf')).exists():
            pdf = src / (stem + '.pdf')
        else:
            pdf = out / (stem + '.pdf')
            req = urllib.request.Request(ODS.format(sym), headers={'User-Agent': 'Mozilla/5.0'})
            pdf.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        raw = text_of(pdf)
        paras, foot = split(raw, start, end)
        d = out / 'international' / folder
        d.mkdir(parents=True, exist_ok=True)
        pre = [p for p in paras if not re.match(r'^\d+\. ', p)]
        ops = [p for p in paras if re.match(r'^\d+\. ', p)]
        files = {'preamble.md': '# Preamble\n\n' + '\n\n'.join(pre) + '\n'}
        for p in ops:
            n = p.split('.')[0]
            files[f'paragraph-{n}.md'] = f'# Paragraph {n}\n\n{p}\n'
        if foot:
            files['footnotes.md'] = '# Footnotes\n\n' + '\n\n'.join(foot) + '\n'
        files['README.md'] = (
            f'# {title}\n\n'
            f'Adopted by the United Nations General Assembly, {meeting}; document {sym}.\n\n'
            f'Official text (English): <{ODS.format(sym)}>\n\n'
            'Reference text named by the Constitution of Turkmenistan, Article 2 (the permanent neutrality of '
            'Turkmenistan recognised by the General Assembly resolutions of 12 December 1995 and 3 June 2015). '
            'It is not part of the law of Turkmenistan as such; it is held here because the Constitution names it.\n\n'
            'One file per paragraph: `preamble.md`, `paragraph-N.md` (operative paragraphs)'
            + (', `footnotes.md`' if foot else '') + '. Rebuilt by `tools/constitution/append.py`.\n')
        clean = norm(' '.join(l.strip() for l in raw.splitlines() if not FURNITURE.match(l.strip())
                              and not l.strip().startswith(sym)))
        for p in paras + foot:
            tot += 1
            ok += norm(p) in clean
        for k, v in files.items():
            (d / k).write_text(v, encoding='utf-8', newline='\n')
        print(sym, len(pre), 'preamble paragraphs,', len(ops), 'operative,', len(foot), 'footnotes')
    print(f'{ok}/{tot} match')


MEJLIS = 'https://mejlis.gov.tm/single-law/107?lang=tm'


def notes(out, htmlfile=None):
    import html, json
    if htmlfile:
        s = Path(htmlfile).read_text(encoding='utf-8')
    else:
        req = urllib.request.Request(MEJLIS, headers={'User-Agent': 'Mozilla/5.0'})
        s = urllib.request.urlopen(req, timeout=60).read().decode('utf-8')
    t = html.unescape(re.sub(r'<[^>]+>', '\n', s))
    L = [x for x in (norm(y) for y in t.split('\n')) if x]
    pub = next(x for x in L if x.startswith('(Türkmenistanyň Mejlisiniň Maglumatlary'))
    amend = next(x for x in L if 'Konstitusion kanunlary esasynda girizilen' in x)
    i = L.index('3-nji madda')
    eif = L[i + 1].lstrip('. ')
    signed = ' '.join(L[i + 4:i + 7])
    status, ntes = [], []
    for k, x in enumerate(L):
        if 'güýjüni ýitiren diýip ykrar edilen' in x:
            j = k
            while not re.search(r'madda$', L[j]):
                j -= 1
            art = (L[j - 1] + ' ' + L[j]) if L[j] == 'madda' else L[j]
            note = ' '.join(L[j + 1:k + 1])
            m = re.search(r'(\d\d)\.(\d\d)\.(\d{4}) ý\. № ([\w-]+)', note)
            status.append({'provision': art, 'state': 'repealed',
                           'by': f'Türkmenistanyň Konstitusion kanuny № {m.group(4)}',
                           'date': f'{m.group(3)}-{m.group(2)}-{m.group(1)}', 'note': note, 'source': MEJLIS})
    ntes.append({'provision': 'Konstitusion kanun № 448-V (2016-09-14), Türkmenistanyň Konstitusiýasyny rejelenen '
                 'görnüşde tassyklamak hakynda', 'note': pub, 'source': MEJLIS})
    ntes.append({'provision': 'Konstitusion kanun № 448-V, 3-nji madda', 'note': eif, 'source': MEJLIS})
    ntes.append({'provision': 'Konstitusion kanun № 448-V, signature', 'note': signed, 'source': MEJLIS})
    ntes.append({'provision': 'Türkmenistanyň Konstitusiýasy', 'note': amend, 'source': MEJLIS})
    page = norm(' '.join(L))
    quoted = [n['note'] for n in ntes] + [st['note'] for st in status]
    ok = sum(q in page for q in quoted)
    d = Path(out) / 'konstitusiya'
    d.mkdir(parents=True, exist_ok=True)
    (d / 'notes.json').write_text(json.dumps({'status': status, 'notes': ntes}, ensure_ascii=False, indent=2) + '\n',
                                  encoding='utf-8', newline='\n')
    print(f'{len(status)} status, {len(ntes)} notes; {ok}/{len(quoted)} match')


if __name__ == '__main__':
    if sys.argv[1] == '--notes':
        notes(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        main()
