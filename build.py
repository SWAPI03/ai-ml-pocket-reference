"""Build the app: validate every card, example, project and drill, then
inject them into app/template.html and write docs/index.html.

Usage:  python build.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'content'))

import cards_ml, cards_stats, cards_dl, cards_cv, cards_nlp, cards_gen, cards_ops  # noqa: E402
import cards_extra, cards_git, cards_cmd, projects as projects_mod, drills, ranks, visuals  # noqa: E402
import examples_ml, examples_dl, examples_gen, examples_git  # noqa: E402

TEMPLATE = ROOT / 'app' / 'template.html'
VISUALS_JS = ROOT / 'app' / 'visuals.js'
OUTPUT = ROOT / 'docs' / 'index.html'

# Real-life examples, keyed by card title.
EXAMPLES = {**examples_ml.S, **examples_dl.S, **examples_gen.S, **examples_git.S}

# This is a general field reference, so these terms must never appear in it.
KEEP_OUT = ('MIRAGE', 'FlyRank', 'CVE Copilot', 'playlist', 'Swapnil')

CATS = [
    {'id': 'ml', 'name': 'Machine learning', 'color': '#3b4fd8', 'ink': '#ffffff'},
    {'id': 'stats', 'name': 'Statistics and maths', 'color': '#9d8cff', 'ink': '#0b1433'},
    {'id': 'dl', 'name': 'Deep learning', 'color': '#4fc1c6', 'ink': '#0b1433'},
    {'id': 'cv', 'name': 'Computer vision', 'color': '#ff9e6b', 'ink': '#0b1433'},
    {'id': 'nlp', 'name': 'NLP', 'color': '#f59fd0', 'ink': '#0b1433'},
    {'id': 'gen', 'name': 'Gen AI and LLMs', 'color': '#f7e463', 'ink': '#0b1433'},
    {'id': 'ops', 'name': 'MLOps and data', 'color': '#e8452c', 'ink': '#ffffff'},
    {'id': 'git', 'name': 'Git', 'color': '#67b7ff', 'ink': '#0b1433'},
    {'id': 'cmd', 'name': 'Commands and code', 'color': '#dfe5ff', 'ink': '#0b1433'},
]

# Learning-order groups per subject: (name, count) takes the next `count`
# cards in file order; (name, [positions]) picks cards by 1-based position.
GROUPS = {
    'ml': [('Foundations', 6), ('Data preparation', 4), ('Supervised models', 11),
           ('Unsupervised learning', 3), ('Evaluation and tuning', 7), ('Advanced and applied', 7)],
    'stats': [('Probability', 3), ('Inference and testing', 6), ('Maths for ML', 4)],
    'dl': [('Neural network basics', 4), ('Training deep networks', 7), ('CNNs', 5),
           ('Sequences and transformers', 6), ('Generative models', 3)],
    'cv': [('Images and architectures', 2), ('Detection and segmentation', 3), ('Beyond classification', 3)],
    'nlp': [('Classic NLP', 3), ('Tasks and models', 3)],
    'gen': [('LLM fundamentals', 4), ('Prompting', 3), ('RAG and evaluation', 7),
            ('Fine-tuning and alignment', 5), ('Tools, agents and safety', 3), ('LLMs in production', 3)],
    'ops': [('Foundations', 4), ('Build and ship', 4), ('Run in production', 5), ('Data engineering and cloud', 4)],
    'git': [('Mental model and setup', 4), ('Saving snapshots', 8), ('Branching and merging', 5),
            ('Sharing with remotes', 5), ('Undoing mistakes', 8), ('Investigating history', 3),
            ('Power tools', 3), ('Putting it together', 1)],
    'cmd': [('Environment and shell', [1, 2, 3]), ('Data wrangling and plots', [10, 11, 12, 13, 30]),
            ('SQL', [25, 26, 27, 28]), ('scikit-learn', [14, 15]), ('TensorFlow and Keras', [16, 17, 18, 19, 20]),
            ('Vision and NLP libraries', [21, 32]), ('LLM apps and demos', [22, 23, 24, 31]),
            ('Serving and MLOps tools', [4, 5, 6, 7, 8, 9, 29, 33])],
}

CARD_MODULES = (cards_ml, cards_stats, cards_dl, cards_cv, cards_nlp, cards_gen,
                cards_ops, cards_extra, cards_git, cards_cmd)

errors = []


def order_cards():
    """Put each subject's cards into its learning-order groups."""
    raw = [c for mod in CARD_MODULES for c in mod.CARDS]
    out = []
    for cat in CATS:
        cid = cat['id']
        mine = [c for c in raw if c['c'] == cid]
        ordered, pos = [], 0
        for gname, spec in GROUPS[cid]:
            if isinstance(spec, int):
                idxs = list(range(pos + 1, pos + spec + 1))
                pos += spec
            else:
                idxs = spec
            for i in idxs:
                card = dict(mine[i - 1])
                card['g'] = gname
                ordered.append(card)
        if len(ordered) != len(mine) or len({c['t'] for c in ordered}) != len(mine):
            errors.append(f'group mapping for {cid} covers {len(ordered)} of {len(mine)} cards')
        cat['groups'] = [g for g, _ in GROUPS[cid]]
        out += ordered
    return out


def add_ids_and_examples(cards):
    seen = set()
    for c in cards:
        c['id'] = f"{c['c']}-{re.sub(r'[^a-z0-9]+', '-', c['t'].lower()).strip('-')[:40]}"
        if c['id'] in seen:
            errors.append('duplicate id ' + c['id'])
        seen.add(c['id'])
        if 'q' in c and 'a' not in c:
            errors.append('question without answer ' + c['t'])
        ex = EXAMPLES.get(c['t'])
        if not ex:
            errors.append('no real-life example for ' + c['t'])
        elif sum(1 for o in ex[1] if o[1]) != 1:
            errors.append('example must have exactly one best option: ' + c['t'])
        else:
            c['sc'] = ex
    extra = set(EXAMPLES) - {c['t'] for c in cards}
    if extra:
        errors.append('examples with no matching card: ' + ', '.join(sorted(extra)))


def add_visuals(cards):
    """Attach each card's picture spec and check every card has a valid one."""
    titles = {c['t'] for c in cards}
    for t in sorted(set(visuals.V) - titles):
        errors.append('picture for a card that does not exist: ' + t)
    for c in cards:
        v = visuals.V.get(c['t'])
        if not v:
            errors.append('no picture for ' + c['t'])
            continue
        kind = v[0]
        if kind in visuals.KINDS:
            if len(v) < 2 or v[1] not in visuals.KINDS[kind]:
                errors.append(f'unknown {kind} picture {v[1:2]} for {c["t"]}')
        elif kind not in visuals.HTML_TYPES:
            errors.append(f'unknown picture type {kind} for {c["t"]}')
        c['v'] = v


def link_projects(cards):
    """Resolve each project stage's concept titles to card ids, and record
    on each card which projects use it."""
    title_to_id = {c['t'].lower(): c['id'] for c in cards}
    used_in, out = {}, []
    for p in projects_mod.PROJECTS:
        p = dict(p)
        p['ink'] = '#ffffff' if p['color'] in ('#3b4fd8', '#e8452c') else '#0b1433'
        p['repo'] = p['repo'].strip('\n')
        stages = []
        for si, s in enumerate(p['stages']):
            s = dict(s)
            s['code'] = s['code'].strip('\n')
            ids = []
            for t in s['concepts']:
                cid = title_to_id.get(t.lower())
                if not cid:
                    errors.append(f'project {p["id"]} stage {si + 1}: no card titled "{t}"')
                    continue
                ids.append(cid)
                uses = used_in.setdefault(cid, [])
                if not any(u['p'] == p['id'] and u['s'] == si for u in uses):
                    uses.append({'p': p['id'], 's': si, 'n': p['short']})
            s['concepts'] = ids
            stages.append(s)
        p['stages'] = stages
        out.append(p)
    return out, used_in


def check_text(o, where):
    """No em dashes and nothing personal, anywhere in the content."""
    if isinstance(o, str):
        if '\u2014' in o:  # em dash
            errors.append('em dash in ' + where)
        for bad in KEEP_OUT:
            if bad in o:
                errors.append(f'"{bad}" should not appear ({where})')
    elif isinstance(o, dict):
        for k, v in o.items():
            check_text(v, f'{where}.{k}')
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o):
            check_text(v, f'{where}[{i}]')


def check_drills():
    for d in drills.D:
        n = len(d['code'].split('\n'))
        if d['m'] == 'fill' and '____' not in d['code']:
            errors.append('fill drill without a blank: ' + d['sc'][:50])
        if d['m'] == 'spot' and (not d['bad'] or any(b < 1 or b > n for b in d['bad'])):
            errors.append('spot drill bad line out of range: ' + d['sc'][:50])


def check_ranks(n_cards):
    xps = [r['xp'] for r in ranks.RANKS]
    if xps[0] != 0 or any(a >= b for a, b in zip(xps, xps[1:])):
        errors.append('rank XP thresholds must start at 0 and go up')
    if len({r['r'] for r in ranks.RANKS}) != len(ranks.RANKS):
        errors.append('rank letters must be unique')
    max_xp = n_cards * ranks.LEARN_XP + len(drills.D) * ranks.DRILL_XP
    if xps[-1] > max_xp:
        errors.append(f'top rank needs {xps[-1]} XP but only {max_xp} can be earned')
    return max_xp


def js(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def main():
    cards = order_cards()
    add_ids_and_examples(cards)
    add_visuals(cards)
    projects, used_in = link_projects(cards)
    check_text(cards, 'cards')
    check_text(projects, 'projects')
    check_text(drills.D, 'drills')
    check_drills()
    check_text(ranks.RANKS, 'ranks')
    max_xp = check_ranks(len(cards))
    if errors:
        print('\n'.join(errors))
        sys.exit(1)

    for c in cards:
        if c['id'] in used_in:
            c['used'] = used_in[c['id']]

    html = TEMPLATE.read_text(encoding='utf-8')
    html = html.replace('/*VISUALS*/', VISUALS_JS.read_text(encoding='utf-8'))
    html = (html.replace('/*CATS*/', js(CATS)).replace('/*CARDS*/', js(cards))
                .replace('/*PROJECTS*/', js(projects)).replace('/*DRILLS*/', js(drills.D))
                .replace('/*RANKS*/', js({'learn': ranks.LEARN_XP, 'drill': ranks.DRILL_XP, 'ranks': ranks.RANKS})))
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(html, encoding='utf-8')

    fills = sum(d['m'] == 'fill' for d in drills.D)
    print(f'{len(cards)} cards {dict(Counter(c["c"] for c in cards))}')
    print(f'{len(projects)} projects, {sum(len(p["stages"]) for p in projects)} stages, '
          f'{len(drills.D)} drills ({fills} fill, {len(drills.D) - fills} spot)')
    print(f'{len(ranks.RANKS)} ranks, {max_xp} XP available, top rank at {ranks.RANKS[-1]["xp"]}')
    print(f'wrote {OUTPUT.relative_to(ROOT)} ({len(html) // 1024} KB)')


if __name__ == '__main__':
    main()
