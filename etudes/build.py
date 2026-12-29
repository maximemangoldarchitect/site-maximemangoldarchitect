"""Build a self-contained, private study from an edition folder outside Git."""
import argparse, base64, json
from pathlib import Path

def build(source, target):
    data = json.loads((source/'edition.json').read_text(encoding='utf-8'))
    ids = [frame[0] for project in data['projects'] for frame in project[-1]]
    if len(set(ids)) != len(ids):
        raise ValueError('Each image needs a unique number')
    refs = data['covers'] + data['drawings'] + [r[0] for r in data['atlas']] + [r[2] for r in data['fields']]
    refs += [i for group in data['sequence'] + data['films'] for i in group]
    if set(refs) - set(ids):
        raise ValueError('Unknown image number')
    if not all(type(i) is int for i in ids):
        raise ValueError('Use integer image identifiers')
    data['sources'] = {i:'data:image/webp;base64,' + base64.b64encode(
        (source/'images'/f'{i}.webp').read_bytes()).decode() for i in ids}
    template = Path(__file__).with_name('template.html').read_text(encoding='utf-8')
    payload = json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
    target.write_text(template.replace('/*EDITION*/null',payload),encoding='utf-8')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('target',type=Path)
    options = p.parse_args()
    build(options.source,options.target)
