"""Recheck the word-index locations used in revision 34.

python scripts/register34.py B123_kittan.pdf    (TU12, DOI 10.15026/75484)

Only index numbers, locations, frequencies and same-line adjacency are
machine-read. Glyph numbers in READINGS are editorial comparisons with
the printed glyphs and the indicated studies. The text layer reuses PUA
characters for visibly different forms, e.g. the last shape in entries
1099, 1833 and 1876. Never identify these by text extraction alone.
"""
from collections import defaultdict
import argparse
import csv
import hashlib
from pathlib import Path
import re

import pypdfium2 as pdf

SOURCE = 'https://tufs.repo.nii.ac.jp/record/7681/files/B123_kittan.pdf'
DIGEST = '8f2a9d1abd2722e02873b13610d625fe71a6cea3e8134fb515285d9719d318fb'
OUTPUT = Path(__file__).resolve().parents[1] / 'data' / 'register34.tsv'

# Different numbering systems. Keys are TU12 index numbers; values refer
# to the project's small-script transcription, not codes in TU12.
READINGS = {
    1542: ('247-137-272-131-179', '对读S81第57、60页，末形拟校179，原注073'),
    1099: ('186-149-051-122', '对读S81第57页。此条四见，后块各异'),
    1833: ('272-189-123', '对读S81第57页。此处续在1099之后'),
    2095: ('311-168', '对读S72第674页，下一块另查1876'),
    1876: ('289', '独块，须按前后文定用法'),
    2097: ('311-168-289', 'TU12同条合排。对读S72第554、674页，勿据合排定否定'),
    791: ('146', '对读H12第125页，HU26-13接在2097之后'),
    385: ('土北样', 'JU8、JU38在分排、合排之后均见，另三例不承这两式'),
    544: ('098-339', '据同一词条HU9-37比W0胡志'),
    1772: ('261-315-245', '据HU14-31、HU38-14比W0胡志，另一例有异号'),
    486: ('083', '胡30-33，对读W0，前面两块同收051-122'),
    375: ('061-254-051-098-144', '核可样起首组，比较S81第57页'),
    376: ('061-254-051-122', '核可样起首组，第二形为254，非261'),
    2382: ('康尘样', 'JU36-47是2097的下一块'),
}


def parse(file):
    if hashlib.sha256(file.read_bytes()).hexdigest() != DIGEST:
        raise ValueError('Use the TU12 edition at ' + SOURCE)
    entries = {}
    locations = defaultdict(list)
    with pdf.PdfDocument(str(file)) as doc:
        for page_no in range(72, 177):
            page = doc[page_no - 1]
            text = page.get_textpage()
            body = text.get_text_bounded()
            text.close()
            page.close()
            for part in re.split(r'(?m)(?=^[0-9]+\.\s)', body):
                label = re.match(r'([0-9]+)\.\s', part)
                if not label:
                    continue
                num = int(label[1])
                if num in entries:
                    raise ValueError(f'duplicate index entry {num}')
                # Locations can wrap after the hyphen, e.g. KL2-28 on p.156.
                places = re.findall(r'[A-Z]{2}[0-9]+-[0-9]+', ''.join(part.split()))
                entries[num] = page_no, places
                for place in places:
                    locations[place].append(num)
    if set(entries) != set(range(1, 2477)):
        raise ValueError('index entries missing')
    return entries, locations


def shifted(place, step):
    line, pos = place.split('-')
    return f'{line}-{int(pos) + step}'


def select(entries, locations):
    groups = [
        ('三块', 'JU38-27', (1542, 1099, 1833)),
        ('异行校验', 'JU27-27', (717, 1307, 1495)),
        ('分排', 'JU8-44', (2095, 1876, 385)),
        ('合排', 'JU36-46', (2097, 2382)),
        ('合排', 'JU38-47', (2097, 385)),
        ('合排对照', 'HU26-12', (2097, 791)),
    ]
    for place, num in [('JU14-4',544),('KL26-19',1772),('HU30-33',486)]:
        groups.append(('1099下块', place, (num,)))
    for num in (375, 376):
        groups.append(('可样对照', entries[num][1][0], (num,)))
    for num, n in ((2095, 48), (2097, 3), (1876, 5), (385, 5), (1099, 4)):
        if len(set(entries[num][1])) != n:
            raise ValueError(f'check frequency at {num}')
    # Count only unambiguous indexed neighbors in the same line.
    after = {p: locations.get(shifted(p, 1), []) for p in entries[2095][1]}
    if sum(len(v) == 1 for v in after.values()) != 44 or [
        p for p, v in after.items() if 1876 in v
    ] != ['JU8-44']:
        raise ValueError('check 2095 + 1876')
    selected = {}
    for group, start, nums in groups:
        for offset, expected in enumerate(nums):
            p = shifted(start, offset)
            if locations[p] != [expected]:
                raise ValueError(f'check {p}')
            selected[p] = group
    for num in (1099, 1876, 385):
        for p in entries[num][1]:
            selected.setdefault(p, f'{num}他例')
    for p, group in selected.items():
        num, = locations[p]
        page, refs = entries[num]
        neighbors = []
        for step in (-1, 1):
            following = locations.get(shifted(p, step), [])
            adjacent = following[0] if len(following) == 1 else '—'
            neighbors.append(adjacent)
        reading, note = READINGS.get(num, ('未转号', '与JU38同一块次所收词条不同'))
        yield (p, group, num, page - 4, page, len(refs), *neighbors,
               reading, note, f'{SOURCE}#page={page}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    rows = list(select(*parse(parser.parse_args().pdf)))
    with OUTPUT.open('w', encoding='utf8', newline='') as out:
        writer = csv.writer(out, delimiter='\t', lineterminator='\n')
        writer.writerow('行块 对照 TU12词号 印页 PDF页 该条总见次 同行上块词号 同行下块词号 人工比定 核读说明 索引页'.split())
        writer.writerows(rows)
    print(f'{len(rows)} cases. 2095: 48 locations, 44 indexed successors, one 1876.')
