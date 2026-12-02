#!/usr/bin/env python3
"""Compile the 31 LaTeX documents, then bind the five tomes with navigation.
Uses pdfLaTeX and PyMuPDF. Intermediate PDFs are temporary; existing release
PDFs are not overwritten. Page-count changes require updating A0's locator.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse, hashlib, os, subprocess, tempfile
import fitz
from number_tome import number_pages

SOURCE = Path(__file__).resolve().parent
INFO = {'A0': ('Introduction and grand roadmap', 25), 'A1': ('Weighted prime remainders and the zero criterion', 19), 'A2': ('Cyclotomic CM fields, places and Weil data', 37), 'A3': ('Integral vacua and Galois-conjugate theta jets', 62), 'A4': ('Admissible data, sparse places and prime sums', 46), 'A5': ('Formal groups and divisibility of theta derivatives', 75), 'A6': ('Twisted lattices, heights and the product formula', 14), 'B1': ('Hermitian grids, source forms and row lifts', 142), 'B2': ('Adjoint theta lifts, rank-one norms and equal multiplicities', 68), 'B3': ('Matched theta exchange and the determinant of a chain', 276), 'B4': ('Sharp derivative bounds, definite kernels and quantitative costs', 128), 'B5': ('Seesaw unfolding and integral composite data', 124), 'B6': ('Elementary divisors and local integrality of composite lifts', 153), 'C1': ('Large-gap discrete series and archimedean Bessel estimates', 232), 'C2': ('Bessel unfolding and finite amplitude blocks', 177), 'C3': ('Off-main terms, lattice counts and Schur bounds', 165), 'C4': ('Finite frame densities, local correlations and the global sieve', 137), 'C5': ('Second moments and near-spanning projections', 61), 'C6': ('Theorems A and B: short forms, small index and enough translates', 21), 'D1': ('First factors, gluing lattices and the three exchanges', 92), 'D2': ('False lifts and vanishing of periods', 43), 'D3': ('Deep-level periods and auxiliary completion forms', 78), 'D4': ('Rank-one arithmetic values and heights of twist ratios', 53), 'D5': ('The comparison operator and the height of one lift', 34), 'D6': ('Attached Galois representations and main summands', 40), 'E1': ('Crystalline extension classes and local defect bounds', 131), 'E2': ('First-order congruences and projection denominators', 124), 'E3': ('Anticyclotomic twisting and small Selmer groups', 104), 'E4': ('Regular families of twists and all required denominator bounds', 12), 'E5': ('Theorem C and cancellation of the main amount', 8), 'E6': ('One-sided prime bound and the Riemann hypotheses', 7)}
TITLES = {'A':'Arithmetic and derivative foundations, with A0',
          'B':'Theta lifts and integral estimates',
          'C':'Spanning and the upper comparison',
          'D':'Determinants and arithmetic comparison',
          'E':'Congruences, twisting and the analytic conclusion'}


def compile_document(name, work):
    directory = work / name
    directory.mkdir()
    previous = None
    for attempt in range(1, 7):
        result = subprocess.run(['pdflatex', '-interaction=nonstopmode',
            '-halt-on-error', '-file-line-error', f'-output-directory={directory}',
            name + '.tex'], cwd=SOURCE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = result.stdout.decode('utf-8', errors='replace')
        if result.returncode:
            raise RuntimeError(f'{name}: pdfLaTeX failed\n{log[-6000:]}')
        hashes = {p.suffix: hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in directory.glob(name + '.*') if p.suffix in ('.aux','.toc','.out')}
        if attempt >= 2 and hashes == previous and 'Rerun to get cross-references right' not in log:
            break
        previous = hashes
    else:
        raise RuntimeError(f'{name}: references did not stabilize after six passes')
    if any(x in log for x in ('There were undefined references', 'There were undefined citations', 'Missing character:')):
        raise RuntimeError(f'{name}: unresolved references or missing characters')
    with fitz.open(directory / (name + '.pdf')) as doc:
        expected = INFO[name][1] if name in INFO else 1
        if len(doc) != expected:
            raise RuntimeError(f'{name}: {len(doc)} pages, expected {expected}; update the page locator in A0 before rebuilding')
    print(f'{name}: {expected} pages, references stable after {attempt} passes', flush=True)
    return name, directory / (name + '.pdf')


def bind(tome, files, output):
    ids = (['A0'] if tome == 'A' else ['Tome_' + tome]) + [f'{tome}{i}' for i in range(1,7)]
    with fitz.open() as book:
        toc, offsets, expected_links = [], {}, {}
        for name in ids:
            with fitz.open(files[name]) as src:
                offset = len(book)
                offsets[name] = offset
                book.insert_pdf(src, links=False, annots=True)
                if name in INFO:
                    toc.append([1, name + ' — ' + INFO[name][0], offset + 1])
                    toc.extend([level+1, title, offset+page] for level,title,page in src.get_toc() if page>0)
                for i, page in enumerate(src):
                    for l in page.get_links():
                        kind = l['kind']; new = {'from':l['from']}
                        if kind in (fitz.LINK_GOTO,fitz.LINK_NAMED) and 0 <= l.get('page',-1) < len(src):
                            target = l['page']; point = l.get('to',fitz.Point(0,0))
                            if not isinstance(point,fitz.Point): point = fitz.Point(0,0)
                            if kind == fitz.LINK_NAMED: point = point * src[target].transformation_matrix
                            new.update(kind=fitz.LINK_GOTO,page=offset+target,to=point,zoom=l.get('zoom',0))
                        elif kind == fitz.LINK_URI:
                            new.update(kind=kind,uri=l['uri'])
                        else:
                            raise RuntimeError(f'{name} page {i+1}: unresolved link {l}')
                        book[offset+i].insert_link(new)
                        expected_links.setdefault(offset+i,[]).append(new)
        if tome != 'A':
            for name in ids[1:]:
                matches = [r for r in book[0].search_for(name) if r.x0<90 and 200<r.y0<690]
                if not matches: raise RuntimeError(f'Tome {tome}: missing cover entry {name}')
                r=matches[0]
                l=dict(kind=fitz.LINK_GOTO,from_=fitz.Rect(r.x0,r.y0,book[0].rect.width-66,r.y1),page=offsets[name],to=fitz.Point(0,0))
                l['from']=l.pop('from_')
                book[0].insert_link(l); expected_links.setdefault(0,[]).append(l)
        book.set_toc(toc)
        page_map = [(name, i+1) for name in ids for i in range(INFO[name][1] if name in INFO else 1)]
        number_pages(book, page_map)
        book.set_metadata({'title':f'Tome {tome} — {TITLES[tome]}','author':'Michael Simkin',
                           'subject':'v480-rc4; mathematical prose exposition at stated conditional scopes'})
        target = output / f'Tome_{tome}.pdf'
        if target.exists(): raise FileExistsError(target)
        tmp = target.with_suffix('.tmp.pdf')
        book.save(tmp,garbage=4,deflate=True)
    try:
        with fitz.open(tmp) as doc:
            for page, expected in expected_links.items():
                actual=doc[page].get_links()
                if len(actual)!=len(expected): raise RuntimeError(f'Link count changed on page {page+1}')
                for a,e in zip(actual,expected):
                    if a['kind']!=e['kind'] or max(abs(x-y) for x,y in zip(a['from'],e['from']))>.2:
                        raise RuntimeError(f'Link geometry mismatch on page {page+1}')
                    if e['kind']==fitz.LINK_URI:
                        if a['uri']!=e['uri']: raise RuntimeError(f'URI mismatch on page {page+1}')
                    elif a['page']!=e['page'] or abs(a['to']-e['to'])>.3:
                        raise RuntimeError(f'Link destination mismatch on page {page+1}')
            count=len(doc)
            if count!=sum(INFO[k][1] if k in INFO else 1 for k in ids):
                raise RuntimeError('Bound-page count mismatch')
        tmp.replace(target)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
    print(f'Tome {tome}: {count} pages; {sum(map(len,expected_links.values()))} links verified', flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tomes',nargs='+',choices=list('ABCDE'),default=list('ABCDE'))
    parser.add_argument('--workers',type=int,default=min(4,os.cpu_count() or 1))
    parser.add_argument('--out',type=Path,default=SOURCE.parent/'rebuilt')
    args=parser.parse_args()
    output=args.out.resolve(); output.mkdir(parents=True,exist_ok=True)
    tomes=list(dict.fromkeys(args.tomes))
    if any((output/f'Tome_{t}.pdf').exists() for t in tomes):
        raise SystemExit('Output already exists; choose an empty --out directory.')
    names=[n for t in tomes for n in (['A0'] if t=='A' else ['Tome_'+t])+[f'{t}{i}' for i in range(1,7)]]
    with tempfile.TemporaryDirectory(prefix='grh-latex-') as d:
        work=Path(d)
        with ThreadPoolExecutor(max_workers=max(1,args.workers)) as pool:
            files=dict(pool.map(lambda name:compile_document(name,work),names))
        for tome in tomes: bind(tome,files,output)

if __name__=='__main__': main()
