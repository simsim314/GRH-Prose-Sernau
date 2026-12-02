"""Number a bound tome continuously; keep original manuscript page locators."""
import re
import fitz


def find_folio(page, manuscript, local):
    spans = [s for b in page.get_text('dict')['blocks'] if b['type'] == 0
             for l in b['lines'] for s in l['spans']]
    candidates = [s for s in spans if re.fullmatch(r'\d+', s['text'].strip())
                  and s['bbox'][1] > page.rect.height - 68
                  and abs((s['bbox'][0]+s['bbox'][2])/2-page.rect.width/2)<3]
    if not candidates:
        if local == 1:
            return None
        raise ValueError(f'Missing original folio: {manuscript} p. {local}')
    s = max(candidates, key=lambda s:s['bbox'][1])
    old = int(s['text'])
    if old != local and not (manuscript == 'A1' and 14 <= local <= 19 and old == [3,3,5,6,7,8][local-14]):
        raise ValueError(f'Unexpected original folio {old}: {manuscript} p. {local}')
    return s


def number_pages(book, page_map):
    if len(book) != len(page_map):
        raise ValueError('Incorrect page allocation')
    old_rects = []
    for i, (manuscript, local) in enumerate(page_map):
        p = book[i]
        old = find_folio(p, manuscript, local)
        rect = None
        if old:
            b = fitz.Rect(old['bbox'])
            rect = fitz.Rect(b.x0-.6,b.y0-.4,b.x1+.6,b.y1+.4)
            # Remove only the old folio, not images or mathematical diagrams.
            p.add_redact_annot(rect, fill=False, cross_out=False)
            p.apply_redactions(images=0, graphics=0, text=0)
        old_rects.append(rect)
        baseline = p.rect.height - 26.0
        number = str(i+1)
        font = 'tiro'; size = 11
        x = (p.rect.width - fitz.get_text_length(number,fontname=font,fontsize=size))/2
        p.insert_text((x,baseline), number, fontname=font, fontsize=size, color=(0,0,0))
        if manuscript and not manuscript.startswith('Tome_'):
            p.insert_text((68,baseline), f'{manuscript} p. {local}', fontname='helv', fontsize=8, color=(.36,.36,.36))
    book.set_page_labels([{'startpage':0, 'prefix':'', 'style':'D','firstpagenum':1}])
    return old_rects
